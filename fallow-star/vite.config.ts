import { defineConfig } from 'vite';
export default defineConfig({ base: './', build: { target: 'es2022', chunkSizeWarningLimit: 4000, assetsInlineLimit: 0 }, server: { port: 5180, host: true }, preview: { port: 4180, host: true } });
