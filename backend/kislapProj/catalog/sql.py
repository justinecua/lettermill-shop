SHOP_FONTS = """
    SELECT slug, family, description, category, character_count
    FROM catalog_font
    ORDER BY position, family;
"""

ALL_FONTS = """
    SELECT slug, family, description, category, glyph_count, character_count,
           otf_file, ttf_file, woff2_file, zip_file, updated_at
    FROM catalog_font
    ORDER BY position, family;
"""

FONT_FILES = """
    SELECT slug, otf_file, ttf_file, woff2_file, zip_file
    FROM catalog_font
    WHERE slug = %s;
"""

UPSERT_FONT = """
    INSERT INTO catalog_font
        (slug, family, description, category, glyph_count, character_count,
         otf_file, ttf_file, woff2_file, zip_file, position, updated_at)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (slug) DO UPDATE
    SET family = EXCLUDED.family,
        description = EXCLUDED.description,
        category = EXCLUDED.category,
        glyph_count = EXCLUDED.glyph_count,
        character_count = EXCLUDED.character_count,
        otf_file = EXCLUDED.otf_file,
        ttf_file = EXCLUDED.ttf_file,
        woff2_file = EXCLUDED.woff2_file,
        zip_file = EXCLUDED.zip_file,
        position = EXCLUDED.position,
        updated_at = EXCLUDED.updated_at;
"""

DELETE_OTHER_FONTS = "DELETE FROM catalog_font WHERE NOT (slug = ANY(%s));"

COUNT_FONTS = "SELECT COUNT(*) FROM catalog_font;"

BUNDLE = """
    SELECT price_label, checkout_url, updated_at
    FROM catalog_bundle
    WHERE bundle_id = 1;
"""

SAVE_BUNDLE = """
    INSERT INTO catalog_bundle (bundle_id, price_label, checkout_url, updated_at)
    VALUES (1, %s, %s, %s)
    ON CONFLICT (bundle_id) DO UPDATE
    SET price_label = EXCLUDED.price_label,
        checkout_url = EXCLUDED.checkout_url,
        updated_at = EXCLUDED.updated_at
    RETURNING price_label, checkout_url, updated_at;
"""
