/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        cyber: {
          pink: "#ff00ff",
          blue: "#00ffff",
          purple: "#9d00ff",
          green: "#00ff41",
          dark: "#0a0a0f",
          darker: "#050508",
        },
        neon: {
          pink: "#ff006e",
          cyan: "#06ffa5",
          purple: "#b19cd9",
          blue: "#00d4ff",
        },
      },

      fontFamily: {
        orbitron: ["Orbitron", "sans-serif"],
        audiowide: ["Audiowide", "cursive"],
        cyber: ["Share Tech Mono", "monospace"],
      },

      animation: {
        glow: "glow 2s ease-in-out infinite alternate",
        "pulse-slow": "pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite",
        float: "float 6s ease-in-out infinite",
        scan: "scan 2s linear infinite",
      },

      keyframes: {
        glow: {
          from: {
            textShadow:
              "0 0 10px #fff, 0 0 20px #fff, 0 0 30px #ff00ff, 0 0 40px #ff00ff",
          },
          to: {
            textShadow:
              "0 0 20px #fff, 0 0 30px #00ffff, 0 0 40px #00ffff, 0 0 50px #00ffff",
          },
        },

        float: {
          "0%, 100%": { transform: "translateY(0px)" },
          "50%": { transform: "translateY(-20px)" },
        },

        scan: {
          "0%": { transform: "translateY(-100%)" },
          "100%": { transform: "translateY(100%)" },
        },
      },

      boxShadow: {
        "neon-pink": ({ theme }) =>
          `0 0 5px ${theme("colors.neon.pink")}, 0 0 20px ${theme(
            "colors.neon.pink"
          )}`,

        "neon-cyan": ({ theme }) =>
          `0 0 5px ${theme("colors.neon.cyan")}, 0 0 20px ${theme(
            "colors.neon.cyan"
          )}`,

        "neon-purple": ({ theme }) =>
          `0 0 5px ${theme("colors.neon.purple")}, 0 0 20px ${theme(
            "colors.neon.purple"
          )}`,
      },
    },
  },
  plugins: [],
};
