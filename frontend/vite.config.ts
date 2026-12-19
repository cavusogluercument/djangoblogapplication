import { defineConfig } from 'vite';
const target = process.env.API_TARGET || 'http://127.0.0.1:8000';
export default defineConfig({server:{proxy:{'/blog':target,'/media':target,'/user':target}}});
