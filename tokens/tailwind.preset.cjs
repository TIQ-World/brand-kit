/** TIQWorld Tailwind preset. Usage: presets: [require("./brand-kit/tokens/tailwind.preset.cjs")] */
module.exports = {
  theme: {
    extend: {
      colors: {
        tiq: {
          orange: "#F38026",
          "orange-deep": "#D77426",
          copper: { 500: "#F59047", 600: "#E06824", 700: "#C95616" },
          "orange-text": "#B84A10",
          teal: "#0D9488",
        },
      },
      fontFamily: {
        sans: ["Space Grotesk", "system-ui", "sans-serif"],
        mono: ["JetBrains Mono", "monospace"],
      },
    },
  },
};
