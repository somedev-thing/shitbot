import os
import json
import logging

logger = logging.getLogger('discord')

def load_templates():
    templates = {}
    template_dir = 'bot/utils/templates'
    if not os.path.exists(template_dir):
        logger.warning(f"Template directory '{template_dir}' not found.")
        return templates
    for filename in os.listdir(template_dir):
        if filename.endswith('.json'):
            try:
                with open(os.path.join(template_dir, filename), 'r', encoding='utf-8') as f:
                    templates[filename[:-5]] = json.load(f)
            except Exception as e:
                logger.error(f"Failed to load template {filename}: {e}")
    return templates

# Load them once at import time
TEMPLATES = load_templates()
