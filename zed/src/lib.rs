use zed_extension_api::{self as zed, Result, settings::LspSettings};
struct Dyn;
impl zed::Extension for Dyn {
    fn new() -> Self {
        Self
    }
    fn language_server_command(
        &mut self,
        id: &zed::LanguageServerId,
        worktree: &zed::Worktree,
    ) -> Result<zed::Command> {
        let server_name = id.as_ref();
        let (default_bin, missing_msg) = if server_name == "dcf" {
            ("dcf", "DCF CLI not found. Install dcf on PATH or set lsp.dcf.binary.path.")
        } else {
            ("dyn", "Dyn SDK not found. Install Dyn, then add its bin directory to PATH or set lsp.dyn.binary.path.")
        };
        let binary = LspSettings::for_worktree(server_name, worktree)?.binary;
        let path = binary.as_ref().and_then(|b| b.path.clone())
            .or_else(|| worktree.which(default_bin))
            .ok_or_else(|| missing_msg.to_string())?;
        Ok(zed::Command {
            command: path,
            args: binary
                .as_ref()
                .and_then(|b| b.arguments.clone())
                .unwrap_or_else(|| vec!["lsp".into()]),
            env: binary
                .and_then(|b| b.env)
                .unwrap_or_default()
                .into_iter()
                .collect(),
        })
    }
}
zed::register_extension!(Dyn);
