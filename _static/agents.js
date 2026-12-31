// Under the title of every page: copy it as Markdown for an AI agent, or open it as Markdown.
document.addEventListener('DOMContentLoaded', function () {
  var title = document.querySelector('.rst-content h1');
  if (!title || !/\.html$|\/$/.test(location.pathname)) return;
  var markdown = location.pathname.replace(/\/$/, '/index.html').replace(/\.html$/, '.md');
  var root = document.documentElement.getAttribute('data-content_root') || '';
  var bar = document.createElement('div');
  bar.className = 'for-agents';
  bar.innerHTML = '<button type="button"><svg viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="5.5" y="5.5" width="8" height="8" rx="1.5"/><path d="M10.5 3.5v-.5A1.5 1.5 0 0 0 9 1.5H4A1.5 1.5 0 0 0 2.5 3v5A1.5 1.5 0 0 0 4 9.5h.5"/></svg><span aria-live="polite">Copy for AI agent</span></button>'
    + '<a class="as-markdown">View Markdown</a><a class="connect">Connect your agent (MCP)</a><a href="https://mailsac.com/api-keys">Get a free API key</a>';
  bar.querySelector('.as-markdown').href = markdown;
  bar.querySelector('.connect').href = root + 'services/mcp_server/mcp_server.html';
  if (/mcp_server\.html$/.test(location.pathname)) bar.querySelector('.connect').remove();
  var button = bar.querySelector('button'), label = button.querySelector('span');
  var text = fetch(markdown).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); });
  text.catch(function () { bar.remove(); });
  button.addEventListener('click', function () {
    text.then(function (page) { return navigator.clipboard.writeText(page + '\nThis page: ' + location.origin + location.pathname + '\n'); })
      .then(function () { label.textContent = 'Copied'; }, function () { location.href = markdown; })
      .then(function () { setTimeout(function () { label.textContent = 'Copy for AI agent'; }, 2000); });
  });
  title.insertAdjacentElement('afterend', bar);
});
