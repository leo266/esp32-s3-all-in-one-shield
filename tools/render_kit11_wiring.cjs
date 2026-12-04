// Render the repository-native SVG diagrams into compact customer-facing PNGs.
const fs = require('node:fs');
const path = require('node:path');
const modulePath = process.env.RESVG_MODULE || path.resolve('release-assets/svg-review/node_modules/@resvg/resvg-js');
const {Resvg} = require(modulePath);
const source = path.resolve(process.argv[2] || 'docs/_static/diagrams');
const review = path.resolve(process.argv[3] || 'release-assets/wiring-review');
fs.mkdirSync(review, {recursive:true});
const fontFiles = ['C:/Windows/Fonts/arial.ttf','C:/Windows/Fonts/arialbd.ttf'].filter(fs.existsSync);
for(const name of fs.readdirSync(source).filter(n=>n.startsWith('kit11-')&&n.endsWith('.svg'))){
 const svg = fs.readFileSync(path.join(source,name));
 const result = new Resvg(svg,{font:{fontFiles,loadSystemFonts:!fontFiles.length}}).render().asPng();
 const pngName = name.replace('.svg','.png');
 fs.writeFileSync(path.join(source,pngName),result);
 fs.writeFileSync(path.join(review,pngName),result);
 console.log(pngName,result.length,'bytes');
}
