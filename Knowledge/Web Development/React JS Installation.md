---
topic: Front End, React JS, Web Development
tags:
  - react-js
  - frontend
  - web-development
  - apna-college
created: 2026-11-10
---
To create a React app with Vite:

1. Make sure you have Node.js installed (Vite currently requires Node.js **20.19+ or 22.12+**). <citation src="1"></citation>
2. Open a terminal and run:

```bash
npm create vite@latest //project_name -- --template react
```

3. Go into the project folder, install dependencies, and start the development server:

```bash
cd //project_name
npm install
npm run dev
```

4. Open the local URL shown in the terminal—usually `http://localhost:5173`.

To create a TypeScript version, use `--template react-ts` instead. For a production build, run `npm run build`. <citation src="1,3"></citation>