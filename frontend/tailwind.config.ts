import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}", "./lib/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#17201b",
        panel: "#f7f7f4",
        line: "#d9ded7",
        action: "#1d766f",
        warn: "#a85b2a"
      }
    }
  },
  plugins: []
};

export default config;

