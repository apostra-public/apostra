/**
 * Puts a content security policy nonce on every `<script>` in an app document.
 *
 * An app frame loaded as a `srcdoc` inherits its host page's `script-src`. When
 * that policy allows scripts only by nonce, every inline script the frame runs
 * needs the nonce, and a header cannot list them: an app's inline bundle is far
 * too large to hash into one. Parsing the document is what makes this safe. A
 * bundle holds strings such as `"<script>"`, so rewriting the markup as text
 * would corrupt it, while the parser finds only real script elements and
 * serializes each script's text back unchanged. Nothing runs: a parsed
 * document's scripts do not execute.
 *
 * The document also gets `<meta name="csp-nonce" content="…">`, the same tag the
 * host page carries. An app frame is sandboxed to an opaque origin and cannot
 * read its host's document, so this is how code inside the app learns the
 * nonce, for example to stamp a frame it builds itself.
 */
export function stampScriptNonce(html: string, nonce: string): string {
  const document = new DOMParser().parseFromString(html, 'text/html')
  for (const existing of document.querySelectorAll('meta[name="csp-nonce"]')) {
    existing.remove()
  }
  const meta = document.createElement('meta')
  meta.setAttribute('name', 'csp-nonce')
  meta.setAttribute('content', nonce)
  document.head.prepend(meta)
  for (const script of document.querySelectorAll('script')) {
    script.setAttribute('nonce', nonce)
  }
  return `<!doctype html>${document.documentElement.outerHTML}`
}
