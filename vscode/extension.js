const path = require('node:path');
const vscode = require('vscode');
const { LanguageClient } = require('vscode-languageclient/node');
const clients = new Map();
const watchers = [];
let serial = Promise.resolve();

function resolveServerConfig(folder) {
  const config = vscode.workspace.getConfiguration('dyn', folder?.uri);
  const pathInspect = config.inspect('server.path');
  const argsInspect = config.inspect('server.args');
  const rawPath = pathInspect?.globalValue ?? pathInspect?.defaultValue;
  const rawArgs = argsInspect?.globalValue ?? argsInspect?.defaultValue;
  const command = typeof rawPath === 'string' && rawPath.length > 0 ? rawPath : 'dyn';
  const args = Array.isArray(rawArgs) ? rawArgs : ['lsp'];
  return { command, args };
}

function singleFileDir() {
  const active = vscode.window.activeTextEditor?.document;
  if (active && active.uri.scheme === 'file') {
    return path.dirname(active.uri.fsPath);
  }
  const openDyn = vscode.workspace.textDocuments.find(
    doc => doc.uri.scheme === 'file' && doc.languageId === 'dyn',
  );
  if (openDyn) {
    return path.dirname(openDyn.uri.fsPath);
  }
  const openFile = vscode.workspace.textDocuments.find(doc => doc.uri.scheme === 'file');
  if (openFile) {
    return path.dirname(openFile.uri.fsPath);
  }
  return undefined;
}

async function restart() {
  await Promise.allSettled([...clients.values()].map(client => client.stop()));
  clients.clear();
  watchers.splice(0).forEach(watcher => watcher.dispose());
  if (!vscode.workspace.isTrusted) return;
  const folders = vscode.workspace.workspaceFolders || [undefined];
  for (const folder of folders) {
    const { command, args } = resolveServerConfig(folder);
    const cwd = folder ? folder.uri.fsPath : singleFileDir();
    const server = cwd ? { command, args, options: { cwd } } : { command, args };
    const selector = folder
      ? [{ scheme: 'file', language: 'dyn', pattern: new vscode.RelativePattern(folder, '**/*.dyn') }]
      : [{ scheme: 'file', language: 'dyn' }];
    const watchBase = folder ? folder.uri : (cwd ? vscode.Uri.file(cwd) : undefined);
    const watcher = vscode.workspace.createFileSystemWatcher(
      watchBase ? new vscode.RelativePattern(watchBase, '**/*.{dyn,dcf}') : '**/*.{dyn,dcf}',
    );
    watchers.push(watcher);
    const client = new LanguageClient('dyn', 'Dyn', server, {
      documentSelector: selector, workspaceFolder: folder,
      synchronize: { fileEvents: watcher },
    });
    const key = folder?.uri.toString() || 'single-file';
    clients.set(key, client);
    try {
      await client.start();
    } catch (error) {
      clients.delete(key);
      watcher.dispose();
      const idx = watchers.indexOf(watcher);
      if (idx !== -1) watchers.splice(idx, 1);
      const label = folder?.name || 'single-file';
      vscode.window.showErrorMessage(`Dyn (${label}): ${error.message}`);
    }
  }
}

function scheduleRestart() {
  serial = serial.then(restart).catch(error => vscode.window.showErrorMessage(`Dyn: ${error.message}`));
  return serial;
}

exports.activate = function(context) {
  context.subscriptions.push(
    vscode.commands.registerCommand('dyn.restart', scheduleRestart),
    vscode.workspace.onDidChangeWorkspaceFolders(scheduleRestart),
    vscode.workspace.onDidGrantWorkspaceTrust(scheduleRestart),
    vscode.workspace.onDidChangeConfiguration(event => { if (event.affectsConfiguration('dyn')) scheduleRestart(); }),
  );
  return scheduleRestart();
};

exports.deactivate = async function() {
  await serial;
  await Promise.allSettled([...clients.values()].map(client => client.stop()));
  clients.clear();
  watchers.splice(0).forEach(watcher => watcher.dispose());
};
