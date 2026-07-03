import type { NextConfig } from "next";
import path, { dirname } from "path"

const nextConfig: NextConfig = {
  /* config options here */
  turbopack : {
    root : path.join(__dirname)
  }
};

export default nextConfig;
