"""
Simple script to generate placeholder images for the Football Agency SL website.
Run this script to create placeholder images in the assets/images folder.
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Create images directory if it doesn't exist
os.makedirs('assets/images', exist_ok=True)

# Define image specifications
images = {
    'logo.png': (40, 40, '#39b96b', 'FA'),
    'hero-football.jpg': (500, 300, '#1a1a2e', 'Hero'),
    'latest-news.jpg': (300, 200, '#16213e', 'News'),
    'featured-player.jpg': (300, 200, '#0f3460', 'Player'),
    'upcoming-match.jpg': (300, 200, '#533483', 'Match'),
    'player1.jpg': (260, 200, '#1EB53A', 'Kallon'),
    'player2.jpg': (260, 200, '#0072C6', 'Kamara'),
    'player3.jpg': (260, 200, '#1EB53A', 'Chalobah'),
    'player4.jpg': (260, 200, '#0072C6', 'Bangura'),
    'vision-image.jpg': (300, 200, '#3d1e3d', 'Vision'),
}

def create_placeholder(filename, width, height, color, text):
    """Create a placeholder image with specified dimensions and color."""
    # Create image
    img = Image.new('RGB', (width, height), color=color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a font, fallback to default if not available
    try:
        font_size = min(width, height) // 8
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    # Calculate text position (centered)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    position = ((width - text_width) // 2, (height - text_height) // 2)
    
    # Draw text
    draw.text(position, text, fill='white', font=font)
    
    # Save image
    filepath = os.path.join('assets/images', filename)
    img.save(filepath)
    print(f'Created: {filepath}')

if __name__ == '__main__':
    print('Generating placeholder images...')
    for filename, (width, height, color, text) in images.items():
        create_placeholder(filename, width, height, color, text)
    print('Done! All placeholder images have been created.')
    print('\nNote: Replace these placeholder images with actual football-related images.')

