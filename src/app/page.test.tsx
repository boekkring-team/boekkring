import { renderToStaticMarkup } from "react-dom/server";
import { expect, test } from "vitest";
import HomePage from "./page";

test("the home page introduces Boekkring as its main heading", () => {
  const html = renderToStaticMarkup(<HomePage />);
  expect(html).toContain("<h1>Boekkring</h1>");
});
