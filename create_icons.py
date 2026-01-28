from PIL import Image, ImageDraw, ImageFont
import math

def create_icon(size, filename):
    # Couleurs du thème
    plum = (139, 74, 107)
    plum_dark = (93, 58, 77)
    gold = (201, 160, 80)
    rose_soft = (255, 204, 213)
    
    # Créer l'image avec fond dégradé
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Dessiner un cercle avec dégradé (simulé)
    center = size // 2
    for i in range(center, 0, -1):
        ratio = i / center
        r = int(plum[0] * ratio + plum_dark[0] * (1 - ratio))
        g = int(plum[1] * ratio + plum_dark[1] * (1 - ratio))
        b = int(plum[2] * ratio + plum_dark[2] * (1 - ratio))
        draw.ellipse([center - i, center - i, center + i, center + i], fill=(r, g, b, 255))
    
    # Ajouter un croissant doré stylisé
    moon_size = int(size * 0.35)
    moon_x = center - moon_size // 2
    moon_y = center - moon_size // 2 - int(size * 0.05)
    
    # Croissant (deux cercles qui se chevauchent)
    draw.ellipse([moon_x, moon_y, moon_x + moon_size, moon_y + moon_size], fill=gold)
    draw.ellipse([moon_x + int(moon_size * 0.3), moon_y, moon_x + moon_size + int(moon_size * 0.3), moon_y + moon_size], fill=plum)
    
    # Étoile dorée
    star_size = int(size * 0.12)
    star_x = center + int(size * 0.15)
    star_y = center - int(size * 0.15)
    
    # Dessiner une étoile simple
    points = []
    for i in range(5):
        angle = math.radians(i * 72 - 90)
        outer_x = star_x + int(star_size * math.cos(angle))
        outer_y = star_y + int(star_size * math.sin(angle))
        points.append((outer_x, outer_y))
        
        inner_angle = math.radians(i * 72 - 90 + 36)
        inner_x = star_x + int(star_size * 0.4 * math.cos(inner_angle))
        inner_y = star_y + int(star_size * 0.4 * math.sin(inner_angle))
        points.append((inner_x, inner_y))
    
    draw.polygon(points, fill=gold)
    
    # Ajouter un petit cœur rose en bas
    heart_y = center + int(size * 0.2)
    heart_size = int(size * 0.08)
    draw.ellipse([center - heart_size - 2, heart_y, center - 2, heart_y + heart_size], fill=rose_soft)
    draw.ellipse([center + 2, heart_y, center + heart_size + 2, heart_y + heart_size], fill=rose_soft)
    draw.polygon([
        (center - heart_size - 2, heart_y + heart_size // 2),
        (center, heart_y + heart_size + int(heart_size * 0.7)),
        (center + heart_size + 2, heart_y + heart_size // 2)
    ], fill=rose_soft)
    
    # Bordure dorée subtile
    draw.ellipse([2, 2, size - 3, size - 3], outline=gold, width=max(2, size // 64))
    
    img.save(filename, 'PNG')
    print(f"Icône créée: {filename}")

# Créer les deux tailles d'icônes
create_icon(192, '/home/claude/journal-islamique/icon-192.png')
create_icon(512, '/home/claude/journal-islamique/icon-512.png')
print("✅ Icônes créées avec succès!")
