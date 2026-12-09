/** @type {import('next').NextConfig} */
const nextConfig = {
  async rewrites() {
    // The portfolio is a static page in public/portfolio; serve it at /portfolio.
    return [{ source: "/portfolio", destination: "/portfolio/index.html" }];
  },
};

export default nextConfig;
