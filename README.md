# 🚀 SPACE INVADER

A console-based Space Invader game in C featuring ASCII art, smooth controls, and a menu-driven interface. Players move a spaceship to shoot descending enemies, earn points, and enjoy retro-style visuals inspired by the classic arcade game.

---

## 🎮 Features

- **Classic Gameplay**: Move your spaceship left and right, shoot enemies, and survive the invasion
- **Two Enemy Types**:
  - Normal Enemies (M): Worth 50 points each
  - Shielded Enemies (O): Must be hit twice to destroy
- **Enemy AI**: Enemies shoot randomly and move in coordinated patterns
- **Score System**: Earn points for each enemy destroyed, with bonus points for quick victories
- **Smooth Controls**: Real-time keyboard input for responsive movement and shooting
- **Game States**: Welcome screen, active gameplay, victory/defeat screens
- **Windows Console**: Full-featured console-based interface with cursor control

---

## 🎯 How to Play

### Controls
| Key | Action |
|-----|--------|
| **A** | Move Left |
| **D** | Move Right |
| **M** | Shoot |

### Objective
- **Survive** as long as possible
- **Destroy** all enemies before they reach you
- **Maximize** your score to earn bonus points

### Game Rules
1. You control a spaceship (character 'A') at the bottom of the screen
2. Enemies (M and O) move left and right, dropping down periodically
3. Shoot enemies with your laser (^) to earn points
4. If an enemy reaches the bottom row, it's game over
5. If an enemy laser hits you, it's game over
6. Win by destroying all enemies

---

## 💻 System Requirements

- **Platform**: Windows (uses Windows-specific libraries)
- **Compiler**: Dev-C++, MinGW, or any C compiler with Windows support
- **Dependencies**:
  - `stdio.h` - Standard I/O
  - `stdlib.h` - Standard library functions
  - `conio.h` - Console I/O (Windows)
  - `windows.h` - Windows API (cursor control, sleep)
  - `time.h` - Random number seeding

---

## 📥 Installation & Compilation

### Using Dev-C++
1. Open Dev-C++
2. Go to **File → New → Project**
3. Select **Console Application**
4. Copy the code from `CCP project SPACE INVADER.c` into the project
5. Click **Execute → Compile & Run** (or press `Ctrl+F11`)

### Using Command Line (MinGW)
```bash
gcc -o space_invader "CCP project SPACE_INVADER.c" -lwinmm
space_invader.exe
```

---

## 🎮 Gameplay Walkthrough

1. **Welcome Screen**: Press any key to start the game
2. **Active Game**: 
   - Use A/D to move your spaceship
   - Press M to shoot
   - Destroy enemies and avoid their fire
3. **Victory**: Destroy all enemies and see your final score
4. **Defeat**: If you get hit or an enemy reaches the bottom, game over

---

## 🔧 Game Mechanics

### Scoring System
- **Normal Enemy Kill**: +50 points
- **Shielded Enemy Kill**: +50 points (but requires 2 hits)
- **Speed Bonus**: Bonus points = (Total Enemies × 20) - Game Loop Counter
  - Finish quickly to maximize bonus points

### Difficulty Scaling
- Enemy speed increases as you destroy more enemies
- Enemies shoot more frequently as they get closer

### Game Elements
| Character | Description |
|-----------|-------------|
| A | Player Spaceship |
| ^ | Player Laser |
| M | Normal Enemy |
| O | Shielded Enemy |
| U | Enemy Laser |
| X | Explosion |

---

## 📁 Project Structure

```
SPACE_INVADER/
├── CCP project SPACE INVADER.c    # Main game source code
├── README.md                        # Documentation (this file)
```

---

## 🐛 Known Limitations

- **Windows Only**: Uses Windows-specific libraries (cannot run on Linux/Mac without modifications)
- **Console-Based**: Runs in Windows command prompt/terminal
- **Fixed Screen Size**: Game world is 23×40 characters (optimized for Dev-C++)
- **No Persistence**: High scores are not saved between sessions

---

## 🚀 Future Enhancements

- [ ] Cross-platform support (Linux/Mac compatibility)
- [ ] High score saving/leaderboard
- [ ] Sound effects
- [ ] Multiple difficulty levels
- [ ] Power-ups and special weapons
- [ ] Animated sprites
- [ ] Boss levels

---

## 💡 Code Highlights

### Key Functions
- `initializeWorld()` - Sets up enemy positions at game start
- `displayWorld()` - Renders the game world and score
- `moveCursor()` - Repositions console cursor for smooth animation

### Game Loop
The main game loop handles:
- Enemy and laser movement
- Collision detection
- Player input processing
- Score calculations
- Game state updates

---

## 📝 License

This project is open source and available for educational and personal use.

---

## 👨‍💻 Developer

Created by: **waniafaisal015-hub**

---

## 🎓 Educational Value

This project demonstrates:
- C programming fundamentals
- Array manipulation
- Game loop architecture
- Collision detection
- Windows API usage
- Console-based UI design

---

**Enjoy the game and may you defeat the space invaders! 🛸**
