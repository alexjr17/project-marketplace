// Lee el eslogan de la marca (Configuración → General → Slogan) desde la API y lo deja en src/campana/marca.ts.
// Correr antes de renderizar: node tools/slogan.mjs
import { readFileSync, writeFileSync } from 'node:fs';
const php = readFileSync('D:/laragon/www/project-marketplace/api/app/Services/Settings/BrandIdentityService.php', 'utf8');
const m = php.match(/const\s+SLOGAN\s*=\s*'([^']+)'/);
if (!m) { console.error('No se encontró SLOGAN en BrandIdentityService.php'); process.exit(1); }
writeFileSync('src/campana/marca.ts', `/** Generado por tools/slogan.mjs desde BrandIdentityService::SLOGAN. No editar a mano. */\nexport const SLOGAN = ${JSON.stringify(m[1])};\nexport const SLOGAN_MAYUS = SLOGAN.toLocaleUpperCase('es-CO');\n`);
console.log('Slogan:', m[1]);
