/*
 * Fold Properties on Open (QuantWiki local plugin, no build step).
 *
 * Obsidian has no setting to show Properties collapsed by default. When a note
 * is loaded into a view, MarkdownView.setViewData(data, clear=true) restores the
 * note's saved fold state, including whether Properties is folded. This plugin
 * wraps that method and collapses Properties right afterwards.
 *
 * - Runs on every note load: opening a note, switching a tab to another note,
 *   and restoring tabs at startup. Edits and external changes (clear=false) are
 *   left alone, so a section you expanded stays expanded while you work on it.
 * - setCollapse(true, false) does not write Obsidian's saved fold state.
 * - Wrapped in try/catch, so a future Obsidian change can never stop notes opening.
 */
const { Plugin, MarkdownView } = require("obsidian");

function collapseProperties(view) {
  try {
    const editor = view && view.metadataEditor;
    if (editor && typeof editor.setCollapse === "function") editor.setCollapse(true, false);
  } catch (e) {
    console.warn("[fold-properties-on-open] could not collapse Properties", e);
  }
}

module.exports = class FoldPropertiesOnOpen extends Plugin {
  onload() {
    const proto = MarkdownView.prototype;
    const hadOwn = Object.prototype.hasOwnProperty.call(proto, "setViewData");
    const original = proto.setViewData;
    if (typeof original !== "function") return;

    proto.setViewData = function (data, clear) {
      const result = original.apply(this, arguments);
      if (clear) collapseProperties(this);
      return result;
    };
    this.register(() => {
      if (hadOwn) proto.setViewData = original;
      else delete proto.setViewData;
    });

    // Notes already open when the plugin is switched on.
    this.app.workspace.onLayoutReady(() => {
      this.app.workspace.iterateAllLeaves((leaf) => {
        if (leaf.view instanceof MarkdownView) collapseProperties(leaf.view);
      });
    });
  }
};
