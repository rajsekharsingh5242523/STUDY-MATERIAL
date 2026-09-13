import { createFileRoute } from "@tanstack/react-router";
import { PortfolioPage } from "@/components/portfolio";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "Kai Rivera — Software Developer" },
      { name: "description", content: "Full-stack developer building fast, resilient digital products with thoughtful design." },
      { property: "og:title", content: "Kai Rivera — Software Developer" },
      { property: "og:description", content: "Explore the work, crew, stack, and voyage of full-stack developer Kai Rivera." },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: PortfolioPage,
});
