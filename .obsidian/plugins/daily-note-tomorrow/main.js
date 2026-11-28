const { MarkdownRenderChild, MarkdownRenderer, Plugin, moment } = require("obsidian");

const DATE_FORMAT = "DD MMMM, YYYY - dddd";

module.exports = class DailyNoteTomorrow extends Plugin {
  onload() {
    this.registerMarkdownCodeBlockProcessor("daily-tomorrow", async (_, container, context) => {
      const note = this.app.vault.getFileByPath(context.sourcePath);
      if (!note) return;

      const day = moment(note.basename, DATE_FORMAT, "en", true);
      if (!day.isValid()) return;

      const folder = note.parent?.path;
      const yesterday = day.subtract(1, "day").format(DATE_FORMAT) + ".md";
      const source = folder && folder !== "/" ? folder + "/" + yesterday : yesterday;
      const escapedPath = source.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&");

      const child = new MarkdownRenderChild(container);
      context.addChild(child);
      await MarkdownRenderer.render(
        this.app,
        [
          "```tasks",
          `path regex matches /^${escapedPath}$/`,
          "heading regex matches /^Tomorrow$/i",
          "hide task count",
          "```",
        ].join("\n"),
        container,
        context.sourcePath,
        child,
      );
    });
  }
};
