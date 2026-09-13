import captain from "@/assets/captain-sticker.png";
import navigator from "@/assets/navigator-sticker.png";
import shipwright from "@/assets/shipwright-sticker.png";

export const portfolio = {
  owner: {
    name: "Kai Rivera",
    firstName: "Kai",
    email: "hello@kairivera.dev",
    role: "Full-stack software developer",
    company: "Independent · Bengaluru / Remote",
    tagline: "I turn ambitious ideas into fast, resilient digital products.",
    bounty: "฿ 120,000,000",
    image: captain,
  },
  crew: [
    { name: "Kai", role: "Full-stack Captain", image: captain, tone: "bg-crimson" },
    { name: "Mira", role: "Product Navigator", image: navigator, tone: "bg-purple" },
    { name: "Rowan", role: "DevOps Shipwright", image: shipwright, tone: "bg-forest" },
  ],
  aboutCards: [
    { label: "Experience", value: "06+ years", copy: "Shipping useful products across fintech, commerce, and developer tools.", link: "View timeline", tone: "bg-amber", icon: "⚓" },
    { label: "Off the clock", value: "Ocean miles", copy: "Sketching strange interfaces, brewing coffee, and finding a coastline.", link: "My field notes", tone: "bg-pink", icon: "🌊" },
    { label: "Currently learning", value: "AI systems", copy: "Reliable agent workflows, retrieval design, and edge inference.", link: "Learning log", tone: "bg-purple", icon: "✦" },
  ],
  techCategories: [
    { title: "Frontend", icon: "◈", items: ["React", "TypeScript", "Next.js", "Tailwind", "Motion"] },
    { title: "Backend", icon: "⌘", items: ["Node.js", "Go", "GraphQL", "REST", "tRPC"] },
    { title: "Database & Cloud", icon: "☁", items: ["PostgreSQL", "Redis", "AWS", "Cloudflare", "Supabase"] },
    { title: "Tools", icon: "⌁", items: ["Git", "Linear", "Figma", "Postman", "Vite"] },
    { title: "Mobile & Design", icon: "◇", items: ["React Native", "Expo", "Figma", "Framer", "Storybook"] },
    { title: "DevOps & Deployment", icon: "↑", items: ["Docker", "GitHub Actions", "Vercel", "Terraform", "Sentry"] },
  ],
  timeline: [
    { company: "Northstar Labs", role: "Lead Product Engineer", dates: "2024 — Now", copy: "Leading a small crew building AI-assisted operations software.", image: captain },
    { company: "Atlas Commerce", role: "Senior Full-stack Engineer", dates: "2022 — 2024", copy: "Rebuilt checkout infrastructure used across 14 markets.", image: navigator },
    { company: "Signal Studio", role: "Frontend Engineer", dates: "2020 — 2022", copy: "Created accessible design systems for fast-moving product teams.", image: shipwright },
    { company: "Freelance Waters", role: "Developer & Designer", dates: "2018 — 2020", copy: "Launched thoughtful web products for independent founders.", image: captain },
  ],
  projects: [
    { name: "Tide Finance", type: "Fintech dashboard", tone: "bg-crimson", code: "TIDE/01" },
    { name: "Compass AI", type: "Research workspace", tone: "bg-amber", code: "CMP/02" },
    { name: "Harbor Health", type: "Care coordination", tone: "bg-forest", code: "HBR/03" },
    { name: "Drift Studio", type: "Creative commerce", tone: "bg-purple", code: "DRF/04" },
    { name: "Sailboard", type: "Team planning", tone: "bg-navy", code: "SBR/05" },
    { name: "Signal Room", type: "Realtime analytics", tone: "bg-pink", code: "SGN/06" },
  ],
  services: [
    { title: "Product engineering", copy: "End-to-end web apps built for speed, clarity, and real-world scale.", tone: "bg-crimson", number: "01" },
    { title: "Design systems", copy: "Reusable interfaces that keep product teams moving in one direction.", tone: "bg-amber", number: "02" },
    { title: "Technical direction", copy: "Pragmatic architecture and a calm plan through complex waters.", tone: "bg-purple", number: "03" },
  ],
  stats: [
    { value: "84", label: "Public repos", tone: "bg-crimson" },
    { value: "2.4k", label: "Contributions", tone: "bg-amber" },
    { value: "8.1k", label: "Crew followers", tone: "bg-forest" },
  ],
  activity: [
    { tag: "SHIP", text: "Released Compass AI v2.4", time: "2h ago" },
    { tag: "CODE", text: "Merged resilient queue worker", time: "Yesterday" },
    { tag: "NOTE", text: "Published a guide to edge caching", time: "3d ago" },
  ],
  socials: ["GitHub", "LinkedIn", "Twitter", "Email"],
} as const;

export type Portfolio = typeof portfolio;