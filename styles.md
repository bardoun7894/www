our app should  frontend video call like this   or better   read the detailes design style and make it 
<div class="relative w-full h-screen flex flex-col items-center justify-center bg-gradient-to-br from-gray-100 to-gray-200 overflow-hidden">
  <!-- Main Video -->
  <div class="galileo-glass-elevated w-4/5 h-3/4 rounded-3xl overflow-hidden flex items-center justify-center">
    <video autoplay muted class="w-full h-full object-cover rounded-3xl"></video>
  </div>

  <!-- Mini Self View -->
  <div class="absolute bottom-32 right-12 galileo-glass-subtle w-48 h-32 rounded-2xl overflow-hidden border border-white/20 shadow-md">
    <video autoplay muted class="w-full h-full object-cover rounded-2xl"></video>
  </div>

  <!-- Controls -->
  <div class="absolute bottom-10 flex gap-6">
    <button class="galileo-btn-depth p-4 rounded-full backdrop-blur-md">
      🎤
    </button>
    <button class="galileo-btn-depth p-4 rounded-full backdrop-blur-md bg-red-500/70 hover:bg-red-600/80 text-white">
      ⛔
    </button>
    <button class="galileo-btn-depth p-4 rounded-full backdrop-blur-md">
      🎥
    </button>
  </div>
</div>





## Overview

The Galileo Glass UI is a sophisticated glassmorphism design system inspired by Apple's glass aesthetic. It creates a modern, elegant interface with translucent elements, subtle blur effects, and smooth animations.

## Core Design Principles

1. **Transparency & Blur**: Elements use semi-transparent backgrounds with backdrop blur effects
2. **Layered Depth**: Multiple glass layers create visual hierarchy
3. **Subtle Animations**: Smooth transitions and micro-interactions enhance user experience
4. **Consistent Border Radius**: Rounded corners create a soft, approachable feel
5. **Gradient Backgrounds**: Dynamic gradients add depth and visual interest

## Color System

### Primary Colors
```css
--galileo-bg-primary: #ECECEF;
--galileo-bg-secondary: #F3F4F6;
--galileo-bg-gradient-start: #F3F4F6;
--galileo-bg-gradient-end: #DFE2E8;
```

### Glass Effect Colors
```css
--galileo-glass-bg: rgba(255, 255, 255, 0.15);
--galileo-glass-bg-hover: rgba(255, 255, 255, 0.25);
--galileo-glass-border: rgba(255, 255, 255, 0.3);
--galileo-glass-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
--galileo-glass-blur: blur(20px);
```

### Advanced Glass Variations
```css
--galileo-glass-subtle-bg: rgba(255, 255, 255, 0.1);
--galileo-glass-elevated-bg: rgba(255, 255, 255, 0.25);
--galileo-glass-frosted-bg: rgba(255, 255, 255, 0.2);
--galileo-glass-refraction-bg: radial-gradient(circle at 20% 20%, rgba(255, 255, 255, 0.3) 0%, transparent 50%);
--galileo-glass-depth-bg: rgba(255, 255, 255, 0.15);
--galileo-glass-depth-border: rgba(255, 255, 255, 0.3);
```

### Text Colors
```css
--galileo-text-primary: #414753;
--galileo-text-secondary: #60616A;
--galileo-text-tertiary: #7A7E88;
```

### Interactive Elements
```css
--galileo-interactive-bg: rgba(255, 255, 255, 0.15);
--galileo-interactive-border: rgba(255, 255, 255, 0.3);
--galileo-interactive-hover: rgba(255, 255, 255, 0.25);
```

### Button Gradients
```css
--galileo-btn-gradient: var(--galileo-glass-bg);
--galileo-btn-gradient-hover: var(--galileo-glass-bg-hover);
```

## Component Classes

### Basic Glass Container
```css
.galileo-glass {
  background: var(--galileo-glass-bg);
  border-radius: 24px;
  box-shadow: var(--galileo-glass-shadow);
  backdrop-filter: var(--galileo-glass-blur);
  border: 1px solid var(--galileo-glass-border);
  transform: translateZ(0);
  will-change: transform, opacity;
}
```

### Glass Variations

#### Subtle Glass
```css
.galileo-glass-subtle {
  background: var(--galileo-glass-subtle-bg);
  border-radius: 16px;
  box-shadow: 0 2px 16px 0 rgba(0, 0, 0, 0.05);
  backdrop-filter: blur(15px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}
```

#### Elevated Glass
```css
.galileo-glass-elevated {
  background: var(--galileo-glass-elevated-bg);
  border-radius: 32px;
  box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.15);
  backdrop-filter: blur(25px);
  border: 1px solid rgba(255, 255, 255, 0.3);
}
```

#### Frosted Glass
```css
.galileo-glass-frosted {
  background: 
    radial-gradient(circle at center, rgba(255, 255, 255, 0.3) 0%, rgba(255, 255, 255, 0.15) 70%, transparent 100%),
    var(--galileo-glass-frosted-bg);
  border-radius: 24px;
  box-shadow: var(--galileo-glass-shadow);
  backdrop-filter: var(--galileo-glass-blur);
  border: 1px solid var(--galileo-glass-border);
}
```

#### Refraction Glass
```css
.galileo-glass-refraction {
  background: 
    var(--galileo-glass-refraction-bg),
    var(--galileo-glass-bg);
  border-radius: 24px;
  box-shadow: var(--galileo-glass-shadow);
  backdrop-filter: var(--galileo-glass-blur);
  border: 1px solid var(--galileo-glass-border);
}
```

#### Depth Glass
```css
.galileo-glass-depth {
  background: var(--galileo-glass-depth-bg);
  border-radius: 24px;
  box-shadow: var(--galileo-glass-depth-shadow);
  backdrop-filter: blur(20px);
  border: 1px solid var(--galileo-glass-depth-border);
  position: relative;
}

.galileo-glass-depth::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.4), transparent);
}
```

### Button Styles

#### Primary Button
```css
.galileo-btn {
  background: var(--galileo-btn-gradient);
  border: none;
  color: white;
  border-radius: 50%;
  font-size: 16px;
  font-weight: 500;
  padding: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
  transform: translateZ(0);
  will-change: transform, opacity;
}

.galileo-btn:hover {
  background: var(--galileo-btn-gradient-hover);
}
```

#### Depth Button
```css
.galileo-btn-depth {
  background: var(--galileo-glass-depth-bg);
  border: 1px solid var(--galileo-glass-depth-border);
  box-shadow: 
    0 4px 30px rgba(0, 0, 0, 0.1),
    var(--galileo-glass-depth-inset);
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.galileo-btn-depth:hover {
  background: var(--galileo-glass-elevated-bg);
  border-color: var(--galileo-glass-depth-border);
}
```

### Input Styles
```css
.galileo-input {
  background: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: white;
  border-radius: 24px;
  padding: 12px 20px;
  font-size: 16px;
  transition: all 0.3s ease;
  backdrop-filter: blur(20px);
  box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
}

.galileo-input:focus {
  outline: none;
  border-color: rgba(255, 255, 255, 0.5);
  box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1), 0 0 0 2px rgba(255, 255, 255, 0.2);
}

.galileo-input-glow:focus {
  background: rgba(255, 255, 255, 0.15);
  box-shadow: 
    0 0 0 2px rgba(45, 156, 219, 0.3),
    0 4px 30px rgba(0, 0, 0, 0.1);
}
```

### Panel with Edge Highlight
```css
.galileo-panel-highlight {
  position: relative;
  background: var(--galileo-glass-bg);
  border-radius: 24px;
  box-shadow: var(--galileo-glass-shadow);
  backdrop-filter: var(--galileo-glass-blur);
  border: 1px solid var(--galileo-glass-border);
}

.galileo-panel-highlight::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.4), transparent);
}
```

### Modal Styles
```css
.galileo-modal-backdrop {
  background: rgba(0, 0, 0, 0.3);
  backdrop-filter: blur(13px);
}

.galileo-modal {
  background: rgba(255, 255, 255, 0.74);
  backdrop-filter: blur(45px);
  border-radius: 32px;
  box-shadow: 0 8px 32px 0 rgba(100, 100, 100, 0.15);
  border: 1px solid rgba(200, 200, 200, 0.30);
  transform: scale(0.9);
  opacity: 0;
  transition: all 0.3s ease-out;
}

.galileo-modal.show {
  opacity: 1;
  transform: scale(1);
}
```

## Animation Effects

### Shimmer Effect
```css
.galileo-shimmer {
  position: relative;
  overflow: hidden;
}

.galileo-shimmer::after {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: var(--galileo-shimmer-gradient);
  animation: shimmer var(--galileo-shimmer-duration) ease-in-out infinite;
}

@keyframes shimmer {
  0% {
    left: -100%;
  }
  100% {
    left: 100%;
  }
}


### Background Animations
```css
@keyframes float {
  0%, 100% { transform: translate(0, 0) scale(1); }
  33% { transform: translate(30px, -30px) scale(1.1); }
  66% { transform: translate(-20px, 20px) scale(0.9); }
}

@keyframes pulse {
  0%, 100% { transform: translate(-50%, -50%) scale(1); opacity: 0.2; }
  50% { transform: translate(-50%, -50%) scale(1.1); opacity: 0.3; }
}
```

## Typography

### Font Stack
```css
font-family: 'SF Pro Display', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue', sans-serif;
```

### Text Classes
```css
.galileo-text-primary {
  color: var(--galileo-text-primary);
}

.galileo-text-secondary {
  color: var(--galileo-text-secondary);
}

.galileo-text-tertiary {
  color: var(--galileo-text-tertiary);
}
```

## Implementation Guide

### 1. Setting Up the CSS Variables

First, define the CSS variables in your global stylesheet:

```css
:root {
  /* Galileo Glass UI Colors */
  --galileo-bg-primary: #ECECEF;
  --galileo-bg-secondary: #F3F4F6;
  --galileo-bg-gradient-start: #F3F4F6;
  --galileo-bg-gradient-end: #DFE2E8;
  
  /* Glassmorphism effect variables */
  --galileo-glass-bg: rgba(255, 255, 255, 0.15);
  --galileo-glass-bg-hover: rgba(255, 255, 255, 0.25);
  --galileo-glass-border: rgba(255, 255, 255, 0.3);
  --galileo-glass-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
  --galileo-glass-blur: blur(20px);
  
  /* Button gradient variables */
  --galileo-btn-gradient: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
  --galileo-btn-gradient-hover: linear-gradient(135deg, #8b5cf6 0%, #6366f1 100%);
  
  /* Text colors */
  --galileo-text-primary: #414753;
  --galileo-text-secondary: #60616A;
  --galileo-text-tertiary: #7A7E88;
  
  /* Interactive elements */
  --galileo-interactive-bg: rgba(255, 255, 255, 0.15);
  --galileo-interactive-border: rgba(255, 255, 255, 0.3);
  --galileo-interactive-hover: rgba(255, 255, 255, 0.25);
}
```

### 2. Setting Up the Body Background

```css
body {
  background: linear-gradient(135deg, var(--galileo-bg-gradient-start) 0%, var(--galileo-bg-gradient-end) 100%);
  font-family: 'SF Pro Display', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue', sans-serif;
  color: var(--galileo-text-primary);
  margin: 0;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  transition: background 0.3s ease;
}
```

### 3. Creating Glass Components

Use the predefined classes for consistent glassmorphism effects:

```html
<!-- Basic Glass Container -->
<div class="galileo-glass">
  <!-- Content here -->
</div>

<!-- Subtle Glass Container -->
<div class="galileo-glass-subtle">
  <!-- Content here -->
</div>

<!-- Elevated Glass Container -->
<div class="galileo-glass-elevated">
  <!-- Content here -->
</div>
```

### 4. Implementing Interactive Elements

```html
<!-- Glass Button -->
<button class="galileo-btn">
  Click me
</button>

<!-- Glass Input -->
<input class="galileo-input" type="text" placeholder="Enter text">

<!-- Glass Button with Depth -->
<button class="galileo-btn-depth">
  Click me
</button>
```

### 5. Adding Background Effects

For a more dynamic background, add floating elements:

```html
<div class="absolute inset-0 overflow-hidden">
  <div class="absolute -top-40 -right-40 w-80 h-80 rounded-full opacity-30" style={{
    background: 'var(--galileo-glass-refraction-bg)',
    filter: 'var(--galileo-glass-blur)',
    animation: 'float 20s ease-in-out infinite'
  }}></div>
  <div class="absolute -bottom-40 -left-40 w-80 h-80 rounded-full opacity-30" style={{
    background: 'var(--galileo-glass-refraction-bg)',
    filter: 'var(--galileo-glass-blur)',
    animation: 'float 25s ease-in-out infinite reverse'
  }}></div>
</div>
```

## Tailwind CSS Integration

If you're using Tailwind CSS, you can integrate the glassmorphism design system by adding the following to your `tailwind.config.js`:

```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        galileo: {
          'bg-primary': '#ECECEF',
          'bg-secondary': '#F3F4F6',
          'bg-gradient-start': '#F3F4F6',
          'bg-gradient-end': '#DFE2E8',
          'glass-bg': 'rgba(255, 255, 255, 0.15)',
          'glass-bg-hover': 'rgba(255, 255, 255, 0.25)',
          'glass-border': 'rgba(255, 255, 255, 0.3)',
          'text-primary': '#414753',
          'text-secondary': '#60616A',
          'text-tertiary': '#7A7E88',
          'interactive-bg': 'rgba(255, 255, 255, 0.15)',
          'interactive-border': 'rgba(255, 255, 255, 0.3)',
          'interactive-hover': 'rgba(255, 255, 255, 0.25)',
          'btn-gradient': 'linear-gradient(135deg, #2D9CDB 0%, #023f88 100%)',
          'btn-gradient-hover': 'linear-gradient(135deg, #023f88 0%, #2D9CDB 100%)',
          'glass-subtle-bg': 'rgba(255, 255, 255, 0.1)',
          'glass-elevated-bg': 'rgba(255, 255, 255, 0.25)',
          'glass-frosted-bg': 'rgba(255, 255, 255, 0.2)',
          'glass-depth-bg': 'rgba(255, 255, 255, 0.15)',
          'glass-depth-border': 'rgba(255, 255, 255, 0.3)',
        },
      },
      backdropBlur: {
        'galileo': '20px',
      },
      boxShadow: {
        'galileo': '0 4px 30px rgba(0, 0, 0, 0.1)',
      },
      borderRadius: {
        'galileo': '24px',
        'galileo-sm': '20px',
        'galileo-lg': '32px',
      },
    },
  },
}
```

## Browser Compatibility

For browsers that don't support backdrop-filter, add a fallback:

```css
@supports not (backdrop-filter: blur(1px)) {
  .galileo-glass {
    background: rgba(255, 255, 255, 0.9);
  }
}
```

## Performance Optimization

To ensure smooth performance with glassmorphism effects:

1. Use `transform: translateZ(0)` and `will-change: transform, opacity` for animated elements
2. Limit the number of glass elements on a single page
3. Use hardware acceleration where possible
4. Optimize blur values for performance (15-25px is a good range)

## Customization Tips

1. **Adjust Transparency**: Modify the alpha values in the rgba colors to make elements more or less transparent
2. **Change Blur Intensity**: Adjust the blur value in the backdrop-filter property
3. **Customize Colors**: Replace the color values to match your brand
4. **Modify Border Radius**: Adjust the border-radius values for different visual styles
5. **Add Your Own Gradients**: Create custom gradient backgrounds for unique effects

## Example Implementation

Here's a complete example of a login page using the Galileo Glass UI design system:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Glassmorphism Login</title>
  <style>
    /* Include all the CSS variables and classes from above */
  </style>
</head>
<body>
  <div class="min-h-screen flex items-center justify-center relative overflow-hidden" style={{
    background: 'linear-gradient(135deg, var(--galileo-bg-gradient-start) 0%, var(--galileo-bg-gradient-end) 100%)'
  }}>
    <!-- Animated background elements -->
    <div class="absolute inset-0 overflow-hidden">
      <div class="absolute -top-40 -right-40 w-80 h-80 rounded-full opacity-30" style={{
        background: 'var(--galileo-glass-refraction-bg)',
        filter: 'var(--galileo-glass-blur)',
        animation: 'float 20s ease-in-out infinite'
      }}></div>
      <div class="absolute -bottom-40 -left-40 w-80 h-80 rounded-full opacity-30" style={{
        background: 'var(--galileo-glass-refraction-bg)',
        filter: 'var(--galileo-glass-blur)',
        animation: 'float 25s ease-in-out infinite reverse'
      }}></div>
    </div>
    
    <!-- Glassmorphism overlay -->
    <div class="absolute inset-0" style={{
      background: 'linear-gradient(to bottom, var(--galileo-glass-subtle-bg) 0%, var(--galileo-glass-bg) 100%)',
      backdropFilter: 'var(--galileo-glass-blur)'
    }}></div>

    <!-- Login Form -->
    <div class="max-w-md w-full space-y-8 galileo-glass p-8">
      <div>
        <h2 class="mt-6 text-center text-3xl font-extrabold galileo-text-primary">
          Sign in to your account
        </h2>
      </div>
      
      <form class="mt-8 space-y-6">
        <div>
          <label for="email" class="block text-sm font-medium galileo-text-primary">
            Email address
          </label>
          <div class="mt-1">
            <input
              id="email"
              name="email"
              type="email"
              required
              class="galileo-input w-full"
              placeholder="Enter your email"
            />
          </div>
        </div>

        <div>
          <label for="password" class="block text-sm font-medium galileo-text-primary">
            Password
          </label>
          <div class="mt-1">
            <input
              id="password"
              name="password"
              type="password"
              required
              class="galileo-input w-full"
              placeholder="Enter your password"
            />
          </div>
        </div>

        <div>
          <button type="submit" class="galileo-btn-depth w-full py-3 px-4">
            Sign in
          </button>
        </div>
      </form>
    </div>
  </div>
</body>
</html>
```

This design system provides a comprehensive foundation for creating beautiful, modern glassmorphism interfaces that can be easily adapted to any brand application.