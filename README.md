# Arctic Night Theme for Home Assistant

[![Open in HACS](https://img.shields.io/badge/Available%20in-HACS-41BDF5?logo=home-assistant&logoColor=white)](https://my.home-assistant.io/redirect/hacs_repository/?owner=manospasj&repository=home-assistant-arctic-night-theme&category=theme)

A sleek, high-contrast dark theme for Home Assistant featuring frost-blue accents, built on the [Catppuccin Frappe](https://github.com/catppuccin/catppuccin#-palette) color palette.

## Preview

![Arctic Night Theme Preview](assets/preview.png)

## Installation

### HACS (recommended)

1. Open **HACS** in your Home Assistant instance
2. Click the **three-dot menu** (top right) > **Custom repositories**
3. Paste this repository URL, select **Theme** as the category, and click **Add**
4. Search for "Arctic Night" and click **Download**
5. Restart Home Assistant

### Manual

1. Copy `themes/arctic-night.yaml` into your Home Assistant `config/themes/` directory
2. Add the following to your `configuration.yaml` (if not already present):
   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```
3. Restart Home Assistant

### Dependencies

This theme requires [UIX (UI eXtension)](https://uix.lf.technology) for full styling support. Install it via the [Home Assistant Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Lint-Free-Technology&repository=uix&category=integration) (the service is added automatically) or via HACS by adding `https://github.com/Lint-Free-Technology/uix` as a custom repository in the **Integration** category. If installed via HACS, add the **UI eXtension** integration once under **Settings > Devices & services** afterwards.

### Activating the theme

- **Per user**: Go to your **Profile** (bottom left in the sidebar) and select **Arctic Night** under **Theme**
- **Globally**: Go to **Developer Tools** > **Actions**, call `frontend.set_theme` with `name: Arctic Night`

## Color Palette

Based on Catppuccin Frappe with **blue** (`8caaee`) as the primary accent color, giving the UI a frost-blue arctic feel.

## Credits

- Color palette: [Catppuccin](https://github.com/catppuccin/catppuccin) (Frappe variant)
- Theme structure inspired by [catppuccin/home-assistant](https://github.com/catppuccin/home-assistant)
