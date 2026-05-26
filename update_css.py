import os

css_path = 'style.css'

with open(css_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Add root variables at the beginning
variables = """:root {
    --cor-fundo: #0d1117;
    --cor-card: #161b22;
    --cor-header-terminal: #21262d;
    --cor-borda: #30363d;
    
    --cor-texto: #c9d1d9;
    --cor-texto-secundario: #8b949e;
    --cor-texto-destaque: #ffffff;
    
    --neon-ciano: #00f0ff;
    --neon-verde: #39ff14;
}

"""

# Replace colors
replacements = {
    '#0d1117': 'var(--cor-fundo)',
    '#161b22': 'var(--cor-card)',
    '#21262d': 'var(--cor-header-terminal)',
    '#30363d': 'var(--cor-borda)',
    '#c9d1d9': 'var(--cor-texto)',
    '#8b949e': 'var(--cor-texto-secundario)',
    '#ffffff': 'var(--cor-texto-destaque)',
    '#00f0ff': 'var(--neon-ciano)',
    '#39ff14': 'var(--neon-verde)',
    "font-family: 'Courier New', Courier, monospace; /* Fonte estilo código */": "font-family: 'JetBrains Mono', 'Courier New', monospace; /* Fonte estilo código atualizada */",
    "width: 150px; } /* Ajuste esse valor se a barra quebrar a linha */": "width: 20ch; } /* Ajustado para ch (caracteres) */"
}

for old, new in replacements.items():
    content = content.replace(old, new)

# Now let's handle the media queries
# The original file has one at line 407: @media (max-width: 768px) { ... }
# And another at line 472: @media (max-width: 768px) { ... }

# We will just find the second one and merge it with the first.
import re

# Find all media queries
pattern = re.compile(r'@media \(max-width: 768px\) \{(.*?)\}', re.DOTALL)
matches = pattern.findall(content)

if len(matches) == 2:
    # First match
    first_media = matches[0]
    # Second match
    second_media = matches[1]
    
    # Combined content
    combined_media = f"@media (max-width: 768px) {{{first_media}\n{second_media}}}"
    
    # Replace the first one with the combined
    content = content.replace(f"@media (max-width: 768px) {{{first_media}}}", combined_media)
    
    # Remove the second one entirely, including the header comment before it if needed
    # We will just remove the second one's block
    content = content.replace(f"@media (max-width: 768px) {{{second_media}}}", "")

# Write back
with open(css_path, 'w', encoding='utf-8') as f:
    f.write(variables + content)

print("CSS updated successfully!")
