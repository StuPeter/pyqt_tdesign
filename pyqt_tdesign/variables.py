"""
TDesign style variables converted to Python dictionaries.
These variables are used to generate QSS stylesheets.
"""

# Light theme colors
LIGHT_THEME = {
    # Brand colors
    "brand_color_1": "#f2f3ff",
    "brand_color_2": "#d9e1ff",
    "brand_color_3": "#b5c7ff",
    "brand_color_4": "#8eabff",
    "brand_color_5": "#618dff",
    "brand_color_6": "#366ef4",
    "brand_color_7": "#0052d9",
    "brand_color_8": "#003cab",
    "brand_color_9": "#002a7c",
    "brand_color_10": "#001a57",
    
    # Warning colors
    "warning_color_1": "#fff1e9",
    "warning_color_2": "#ffd9c2",
    "warning_color_3": "#ffb98c",
    "warning_color_4": "#fa9550",
    "warning_color_5": "#e37318",
    "warning_color_6": "#be5a00",
    "warning_color_7": "#954500",
    "warning_color_8": "#713300",
    "warning_color_9": "#532300",
    "warning_color_10": "#3b1700",
    
    # Error colors
    "error_color_1": "#fff0ed",
    "error_color_2": "#ffd8d2",
    "error_color_3": "#ffb9b0",
    "error_color_4": "#ff9285",
    "error_color_5": "#f6685d",
    "error_color_6": "#d54941",
    "error_color_7": "#ad352f",
    "error_color_8": "#881f1c",
    "error_color_9": "#68070a",
    "error_color_10": "#490002",
    
    # Success colors
    "success_color_1": "#e3f9e9",
    "success_color_2": "#c6f3d7",
    "success_color_3": "#92dab2",
    "success_color_4": "#56c08d",
    "success_color_5": "#2ba471",
    "success_color_6": "#008858",
    "success_color_7": "#006c45",
    "success_color_8": "#005334",
    "success_color_9": "#003b23",
    "success_color_10": "#002515",
    
    # Gray colors
    "gray_color_1": "#f3f3f3",
    "gray_color_2": "#eee",
    "gray_color_3": "#e8e8e8",
    "gray_color_4": "#ddd",
    "gray_color_5": "#c6c6c6",
    "gray_color_6": "#a6a6a6",
    "gray_color_7": "#8b8b8b",
    "gray_color_8": "#777",
    "gray_color_9": "#5e5e5e",
    "gray_color_10": "#4b4b4b",
    "gray_color_11": "#393939",
    "gray_color_12": "#2c2c2c",
    "gray_color_13": "#242424",
    "gray_color_14": "#181818",
    
    # Font colors
    "font_white_1": "#ffffff",
    "font_white_2": "rgba(255, 255, 255, .55)",
    "font_white_3": "rgba(255, 255, 255, .35)",
    "font_white_4": "rgba(255, 255, 255, .22)",
    "font_gray_1": "rgba(0, 0, 0, .9)",
    "font_gray_2": "rgba(0, 0, 0, .6)",
    "font_gray_3": "rgba(0, 0, 0, .4)",
    "font_gray_4": "rgba(0, 0, 0, .26)",
    
    # Functional colors
    "brand_color": "#0052d9",
    "warning_color": "#e37318",
    "error_color": "#d54941",
    "success_color": "#2ba471",
    
    # Interactive states
    "brand_color_hover": "#366ef4",
    "brand_color_focus": "#d9e1ff",
    "brand_color_active": "#003cab",
    "brand_color_disabled": "#b5c7ff",
    "brand_color_light": "#f2f3ff",
    "brand_color_light_hover": "#d9e1ff",
    
    # Background colors
    "bg_color_page": "#eee",
    "bg_color_container": "#ffffff",
    "bg_color_container_hover": "#f3f3f3",
    "bg_color_container_active": "#e8e8e8",
    "bg_color_container_select": "#ffffff",
    "bg_color_component": "#e8e8e8",
    "bg_color_component_hover": "#ddd",
    "bg_color_component_active": "#a6a6a6",
    "bg_color_component_disabled": "#eee",
    
    # Text colors
    "text_color_primary": "rgba(0, 0, 0, .9)",
    "text_color_secondary": "rgba(0, 0, 0, .6)",
    "text_color_placeholder": "rgba(0, 0, 0, .4)",
    "text_color_disabled": "rgba(0, 0, 0, .26)",
    "text_color_anti": "#ffffff",
    "text_color_brand": "#0052d9",
    "text_color_link": "#003cab",
    
    # Border colors
    "border_level_1_color": "#e8e8e8",
    "component_stroke": "#e8e8e8",
    "border_level_2_color": "#ddd",
    "component_border": "#ddd",
    
    # Shadow
    "shadow_1": "0 1px 10px rgba(0, 0, 0, .05), 0 4px 5px rgba(0, 0, 0, .08), 0 2px 4px -1px rgba(0, 0, 0, .12)",
    "shadow_2": "0 3px 14px 2px rgba(0, 0, 0, .05), 0 8px 10px 1px rgba(0, 0, 0, .06), 0 5px 5px -3px rgba(0, 0, 0, .1)",
    "shadow_3": "0 6px 30px 5px rgba(0, 0, 0, .05), 0 16px 24px 2px rgba(0, 0, 0, .04), 0 8px 10px -5px rgba(0, 0, 0, .08)",
}

# Dark theme colors
DARK_THEME = {
    # Brand colors
    "brand_color_1": "#1b2f51",
    "brand_color_2": "#173463",
    "brand_color_3": "#143975",
    "brand_color_4": "#103d88",
    "brand_color_5": "#0d429a",
    "brand_color_6": "#054bbe",
    "brand_color_7": "#2667d4",
    "brand_color_8": "#4582e6",
    "brand_color_9": "#699ef5",
    "brand_color_10": "#96bbf8",
    
    # Warning colors
    "warning_color_1": "#4f2a1d",
    "warning_color_2": "#582f21",
    "warning_color_3": "#733c23",
    "warning_color_4": "#a75d2b",
    "warning_color_5": "#cf6e2d",
    "warning_color_6": "#dc7633",
    "warning_color_7": "#e8935c",
    "warning_color_8": "#ecbf91",
    "warning_color_9": "#eed7bf",
    "warning_color_10": "#f3e9dc",
    
    # Error colors
    "error_color_1": "#472324",
    "error_color_2": "#5e2a2d",
    "error_color_3": "#703439",
    "error_color_4": "#83383e",
    "error_color_5": "#a03f46",
    "error_color_6": "#c64751",
    "error_color_7": "#de6670",
    "error_color_8": "#ec888e",
    "error_color_9": "#edb1b6",
    "error_color_10": "#eeced0",
    
    # Success colors
    "success_color_1": "#193a2a",
    "success_color_2": "#1a4230",
    "success_color_3": "#17533d",
    "success_color_4": "#0d7a55",
    "success_color_5": "#059465",
    "success_color_6": "#43af8a",
    "success_color_7": "#46bf96",
    "success_color_8": "#80d2b6",
    "success_color_9": "#b4e1d3",
    "success_color_10": "#deede8",
    
    # Gray colors - same as light theme
    "gray_color_1": "#f3f3f3",
    "gray_color_2": "#eee",
    "gray_color_3": "#e8e8e8",
    "gray_color_4": "#ddd",
    "gray_color_5": "#c6c6c6",
    "gray_color_6": "#a6a6a6",
    "gray_color_7": "#8b8b8b",
    "gray_color_8": "#777",
    "gray_color_9": "#5e5e5e",
    "gray_color_10": "#4b4b4b",
    "gray_color_11": "#393939",
    "gray_color_12": "#2c2c2c",
    "gray_color_13": "#242424",
    "gray_color_14": "#181818",
    
    # Font colors
    "font_white_1": "rgba(255, 255, 255, .9)",
    "font_white_2": "rgba(255, 255, 255, .55)",
    "font_white_3": "rgba(255, 255, 255, .35)",
    "font_white_4": "rgba(255, 255, 255, .22)",
    "font_gray_1": "rgba(0, 0, 0, .9)",
    "font_gray_2": "rgba(0, 0, 0, .6)",
    "font_gray_3": "rgba(0, 0, 0, .4)",
    "font_gray_4": "rgba(0, 0, 0, .26)",
    
    # Functional colors
    "brand_color": "#4582e6",
    "warning_color": "#cf6e2d",
    "error_color": "#c64751",
    "success_color": "#059465",
    
    # Interactive states
    "brand_color_hover": "#2667d4",
    "brand_color_focus": "#173463",
    "brand_color_active": "#699ef5",
    "brand_color_disabled": "#143975",
    "brand_color_light": "#1b2f51",
    "brand_color_light_hover": "#173463",
    
    # Background colors
    "bg_color_page": "#181818",
    "bg_color_container": "#242424",
    "bg_color_container_hover": "#2c2c2c",
    "bg_color_container_active": "#4b4b4b",
    "bg_color_container_select": "#5e5e5e",
    "bg_color_component": "#393939",
    "bg_color_component_hover": "#4b4b4b",
    "bg_color_component_active": "#5e5e5e",
    "bg_color_component_disabled": "#2c2c2c",
    
    # Text colors
    "text_color_primary": "rgba(255, 255, 255, .9)",
    "text_color_secondary": "rgba(255, 255, 255, .55)",
    "text_color_placeholder": "rgba(255, 255, 255, .35)",
    "text_color_disabled": "rgba(255, 255, 255, .22)",
    "text_color_anti": "#ffffff",
    "text_color_brand": "#4582e6",
    "text_color_link": "#4582e6",
    
    # Border colors
    "border_level_1_color": "#393939",
    "component_stroke": "#393939",
    "border_level_2_color": "#5e5e5e",
    "component_border": "#5e5e5e",
    
    # Shadow
    "shadow_1": "0 4px 6px rgba(0, 0, 0, .06), 0 1px 10px rgba(0, 0, 0, .08), 0 2px 4px rgba(0, 0, 0, .12)",
    "shadow_2": "0 8px 10px rgba(0, 0, 0, .12), 0 3px 14px rgba(0, 0, 0, .1), 0 5px 5px rgba(0, 0, 0, .16)",
    "shadow_3": "0 16px 24px rgba(0, 0, 0, .14), 0 6px 30px rgba(0, 0, 0, .12), 0 8px 10px rgba(0, 0, 0, .2)",
}

# Typography
TYPOGRAPHY = {
    "font_family": "pingfang sc, microsoft yahei, arial, sans-serif",
    "font_family_medium": "pingfang sc, microsoft yahei, arial medium, sans-serif",
    
    # Font sizes
    "font_size_body_small": "12px",
    "font_size_body_medium": "14px",
    "font_size_body_large": "16px",
    "font_size_title_small": "14px",
    "font_size_title_medium": "16px",
    "font_size_title_large": "20px",
    "font_size_headline_small": "24px",
    "font_size_headline_medium": "28px",
    "font_size_headline_large": "36px",
    
    # Line heights
    "line_height_body_small": "20px",
    "line_height_body_medium": "22px",
    "line_height_body_large": "24px",
    "line_height_title_small": "22px",
    "line_height_title_medium": "24px",
    "line_height_title_large": "28px",
    "line_height_headline_small": "32px",
    "line_height_headline_medium": "36px",
    "line_height_headline_large": "44px",
}

# Spacing and sizing
SPACING = {
    "size_1": "2px",
    "size_2": "4px",
    "size_3": "6px",
    "size_4": "8px",
    "size_5": "12px",
    "size_6": "16px",
    "size_7": "20px",
    "size_8": "24px",
    "size_9": "28px",
    "size_10": "32px",
    "size_11": "36px",
    "size_12": "40px",
    "size_13": "48px",
    "size_14": "56px",
    "size_15": "64px",
    "size_16": "72px",
}

# Border radius
RADIUS = {
    "radius_small": "2px",
    "radius_default": "3px",
    "radius_medium": "6px",
    "radius_large": "9px",
    "radius_extra_large": "12px",
    "radius_round": "999px",
    "radius_circle": "50%",
}

# Component sizes
COMPONENT_SIZE = {
    "comp_size_xs": "24px",  # Extra small
    "comp_size_s": "28px",   # Small
    "comp_size_m": "32px",   # Medium (default)
    "comp_size_l": "36px",   # Large
    "comp_size_xl": "40px",  # Extra large
}

# Component padding
COMPONENT_PADDING = {
    "comp_padding_xs": "4px 8px",   # Extra small
    "comp_padding_s": "4px 12px",   # Small
    "comp_padding_m": "6px 16px",   # Medium (default)
    "comp_padding_l": "8px 20px",   # Large
    "comp_padding_xl": "10px 24px", # Extra large
}