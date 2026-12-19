import { defineConfig } from 'vite';
export default defineConfig({server:{proxy:{'/blog':'http://127.0.0.1:8000','/media':'http://127.0.0.1:8000','/user':'http://127.0.0.1:8000'}}});
