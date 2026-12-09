/** @type {import('next').NextConfig} */

// Domains whose home page should show the portfolio instead of the AI Video Director tool.
const PORTFOLIO_HOSTS = [
  "aivideodirector.it.com",
  "www.aivideodirector.it.com",
  "visiongen.ai",
  "www.visiongen.ai",
];

const nextConfig = {
  async rewrites() {
    return {
      // beforeFiles runs before the app's "/" page, so it can replace the home page per domain.
      beforeFiles: PORTFOLIO_HOSTS.map((host) => ({
        source: "/",
        has: [{ type: "host", value: host }],
        destination: "/portfolio/index.html",
      })),
      // The portfolio is a static page in public/portfolio; serve it at /portfolio on every domain.
      afterFiles: [{ source: "/portfolio", destination: "/portfolio/index.html" }],
    };
  },
};

export default nextConfig;
