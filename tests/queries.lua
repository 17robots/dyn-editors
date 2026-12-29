vim.opt.runtimepath:prepend(vim.fn.getcwd() .. '/build/nvim-runtime')
vim.treesitter.language.add('dyn')
for _, glob in ipairs({ 'helix/runtime/queries/dyn/*.scm', 'zed/languages/dyn/*.scm', 'neovim/queries/dyn/*.scm' }) do
  for _, file in ipairs(vim.fn.glob(glob, false, true)) do
    vim.treesitter.query.parse('dyn', table.concat(vim.fn.readfile(file), '\n'))
    print('PASS ' .. file)
  end
end
local source = [[
const Count: usize = 4
enum Err { Missing([]const u8), Timeout(i32) }
fn sample<T>(items: []T) usize!Err {
  backing: [Count * 2]u8
  if items.len == 0 { fail .Missing("empty") }
  return #typeof(T).size + #typeof(T).alignment
}
export fn entry "dyn_probe_entry"(base: usize) u32 {
  lanes: f32x4
  #asm("nop")
  return #volatile_load(u32, base)
}
]]
local parser = vim.treesitter.get_string_parser(source, 'dyn')
local root = parser:parse()[1]:root()
assert(not root:has_error(), 'builtin/constant-array fixture must parse')
for _, file in ipairs({ 'helix/runtime/queries/dyn/highlights.scm', 'zed/languages/dyn/highlights.scm', 'neovim/queries/dyn/highlights.scm' }) do
  local query = vim.treesitter.query.parse('dyn', table.concat(vim.fn.readfile(file), '\n'))
  local captured = {}
  for id, node in query:iter_captures(root, source, 0, -1) do
    captured[vim.treesitter.get_node_text(node, source)] = query.captures[id]
  end
  assert(captured['usize'] == 'type.builtin', file .. ': primitive highlight')
  assert(captured['T'] == 'type', file .. ': type parameter highlight')
  assert(captured['Missing'] == 'constant', file .. ': enum shorthand highlight')
  assert(captured['export'] == 'keyword', file .. ': export keyword highlight')
  assert(captured['entry'] == 'function', file .. ': export fn name highlight')
  assert(captured['f32x4'] == 'type.builtin', file .. ': vector type highlight')
  for _, name in ipairs({ '#typeof', '#asm', '#volatile_load' }) do
    assert(captured[name] == 'function.builtin', file .. ': ' .. name .. ' highlight')
  end
  print('PASS builtin captures: ' .. file)
end
local region_source = [[
struct Doc {
  mem: region,
  xs: [..]i32,
  counts: map[str]i32,
}
fn work() []u8 in region out {
  region scratch(from: &out) {
    p := #alloc(i32)
    xs: [..]i32
    #push(&xs, 1)
    _ = p
  }
  in out { return #alloc_many(u8, 4) }
}
]]
local rparser = vim.treesitter.get_string_parser(region_source, 'dyn')
local rroot = rparser:parse()[1]:root()
assert(not rroot:has_error(), 'region/container fixture must parse')
for _, file in ipairs({ 'helix/runtime/queries/dyn/highlights.scm', 'zed/languages/dyn/highlights.scm', 'neovim/queries/dyn/highlights.scm' }) do
  local query = vim.treesitter.query.parse('dyn', table.concat(vim.fn.readfile(file), '\n'))
  local caps = {}
  for id, node in query:iter_captures(rroot, region_source, 0, -1) do
    local text = vim.treesitter.get_node_text(node, region_source)
    caps[text] = caps[text] or {}
    caps[text][query.captures[id]] = true
  end
  assert(caps['region'] and caps['region']['type.builtin'], file .. ': region type highlight')
  assert(caps['region'] and caps['region']['keyword'], file .. ': region keyword highlight')
  assert(caps['map'] and caps['map']['type.builtin'], file .. ': map type highlight')
  for _, name in ipairs({ '#alloc', '#push', '#alloc_many' }) do
    assert(caps[name] and caps[name]['function.builtin'], file .. ': ' .. name .. ' highlight')
  end
  print('PASS region/container captures: ' .. file)
end
vim.cmd.qa()
