/**
 * `@jupyter/ydoc` reads shared types before they are in a document, and Yjs
 * answers each read with a console warning. Written to a terminal, those
 * lines would be timed with the edits: drop that one message.
 */
export function muteYjsPrematureAccess(): void {
  const warn = console.warn.bind(console);
  console.warn = (...args: unknown[]) => {
    if (typeof args[0] === 'string' && args[0].startsWith('Invalid access: Add Yjs type')) {
      return;
    }
    warn(...args);
  };
}
