# glew 2.1.0 (Major v2)

VFX Platform 2025 compatible build package for glew.

## Package Information

- **Package Name**: glew
- **Version**: 2.1.0
- **Major Version**: 2
- **Repository**: vfxplatform-2025/glew-2
- **Description**: OpenGL Extension Wrangler Library

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
glew/
├── 2.1.0/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/glew/2.1.0`

## Version Strategy

This repository contains **Major Version 2** of glew. Different major versions are maintained in separate repositories:

- Major v2: `vfxplatform-2025/glew-2`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
