---
type: daily
date: <% tp.date.now("YYYY-MM-DD", 0, tp.file.title, "DD MMMM, YYYY - dddd") %>
day: <% tp.date.now("dddd", 0, tp.file.title, "DD MMMM, YYYY - dddd") %>
week: <% tp.date.now("GGGG-[W]WW", 0, tp.file.title, "DD MMMM, YYYY - dddd") %>
tags:
  - daily
---
# <% tp.file.title %>

[[<% tp.date.now("DD MMMM, YYYY - dddd", -1, tp.file.title, "DD MMMM, YYYY - dddd") %>|← Yesterday]] · [[<% tp.file.title %>|Today]] · [[<% tp.date.now("DD MMMM, YYYY - dddd", 1, tp.file.title, "DD MMMM, YYYY - dddd") %>|Tomorrow →]]

## `:LiTarget:` Today's Focus

> What are the 1–3 things that would make today a successful day?

1.
2.
3.

## `:LiClipboardList:` Tasks

<%*
const DAILY_FOLDER = "7 - Daily Notes";
const DATE_FORMAT = "DD MMMM, YYYY - dddd";
const MAX_LOOKBACK_DAYS = 30;

let previousFile = null;
for (let i = 1; i <= MAX_LOOKBACK_DAYS; i++) {
    const previousTitle = tp.date.now(
        DATE_FORMAT,
        -i,
        tp.file.title,
        DATE_FORMAT
    );
    const previousPath = `${DAILY_FOLDER}/${previousTitle}.md`;
    const file = tp.app.vault.getAbstractFileByPath(previousPath);
    if (file && file.extension === "md") {
        previousFile = file;
        break;
    }
}
if (previousFile) {
    const previousContent = await tp.app.vault.read(previousFile);
    const headings = [...previousContent.matchAll(/^##\s+(.+)$/gm)];
    let taskSection = null;
    for (const heading of headings) {
        let headingText = heading[1]
            .replace(/[`*_]/g, "")
            .replace(/:[A-Za-z0-9_-]+:/g, "")
            .trim()
            .replace(/:$/, "")
            .trim();
        if (headingText.toLowerCase() === "tasks") {
            const sectionStart =
                heading.index + heading[0].length;
            const rest =
                previousContent.slice(sectionStart);
            const nextHeading =
                rest.search(/^##\s+/m);
            taskSection =
                nextHeading === -1
                    ? rest
                    : rest.slice(0, nextHeading);
            break;
        }
    }
    if (taskSection) {
        const unfinishedTasks = [];
        for (const line of taskSection.split("\n")) {
            const match = line.match(
                /^(\s*)[-*+]\s+\[\s\]\s+(.+?)\s*$/
            );
            if (match) {
                unfinishedTasks.push(
                    `${match[1]}- [ ] ${match[2].trim()}`
                );
            }
        }
        const uniqueTasks = [...new Set(unfinishedTasks)];
        if (uniqueTasks.length > 0) {
            tR += uniqueTasks.join("\n") + "\n";
        }
    }
}
%> 
## `:LiLogs:` Day Log

> Capture the day as it happens. Small things count: events, decisions, conversations, ideas, problems, funny moments.

- 

## `:LiLightbulb:` What I Learned

> One useful thing you learned today.

- 

## `:LiTrophy:` Wins

> What actually got done or went well today?

- 

## `:LiMirrorRectangular:` Reflection

- **What went well?** 
- **What could have been better?** 
- **What should I change tomorrow?** 

## `:LiPin:` Notes

> Anything worth remembering later.

- 