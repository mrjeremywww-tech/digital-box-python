# Digital Box Python 🐍

A virtual pet game where you take care of a python snake in a digital box. You must feed it on time according to a schedule, or it will get angry!

## 🎮 Play Now!

### Option 1: Browser (Easiest - No Installation!)
Simply open `index.html` in any modern web browser!

```bash
# Or start a local server
python3 -m http.server 8000
# Then visit http://localhost:8000
```

### Option 2: Python Version
1. **Install Pygame**:
   ```bash
   # Ubuntu/Debian
   sudo apt install python3-pygame
   
   # Or with pip
   pip3 install pygame
   ```

2. **Run the game**:
   ```bash
   python3 digital_python.py
   # Or use the script:
   ./run.sh
   ```

## Files

| File | Description |
|------|-------------|
| `index.html` | **Browser version** - No installation needed! |
| `digital_python.py` | Python version (Pygame) |
| `run.sh` | Shell script to run Python version |
| `requirements.txt` | Python dependencies |
| `README.md` | This file |

## How to Play

1. **Set Schedule**: First, set your feeding schedule (start time and end time)
2. **Feed on Time**: Click the "FEED PYTHON" button during feeding hours
3. **Don't Be Late**: If you miss the feeding window, the snake gets angry!
4. **Keep Happy**: Regular feeding keeps the snake green and happy

## Controls

| Key | Action |
|-----|--------|
| **MOUSE** | Click the green "FEED PYTHON" button |
| **SPACE** | Alternative way to feed |
| **UP/DOWN** | Adjust hours (setup) |
| **LEFT/RIGHT** | Adjust minutes (setup) |
| **ENTER** | Confirm time selection |

## Game Mechanics

### Hunger System
- Hunger increases over time
- Must feed during the scheduled window
- Missing the window makes the snake angry

### Feeding Window
- Set a start time (e.g., 08:00)
- Set an end time (e.g., 10:00)
- You can only feed during this window
- Missing it decreases happiness significantly

### Mood States
- **🟢 Green**: Happy and well-fed
- **🔴 Red**: Angry and hungry  
- **🟠 Orange**: Warning state

## Tips

- Set a realistic feeding schedule (1-2 hour window)
- Don't forget to check on your python!
- The snake bounces when happy and shakes when angry

Enjoy taking care of your Digital Python! 🐍✨
