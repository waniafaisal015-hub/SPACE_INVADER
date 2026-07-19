#include <stdio.h>
#include <stdlib.h>
#include <conio.h>
#include <windows.h>
#include <time.h>

// Function prototypes
void initializeWorld(char world[][40], int sizey, int sizex, int* totalEnemies);
void displayWorld(char world[][40], int sizey, int sizex, int score);
void moveCursor(int x, int y);

int main()
{
    int sizey = 23;
    int sizex = 40;
    int x, y, yi;

    char world[23][40];  // Fixed size for Dev-C++ compatibility
    char player = 'A';
    char playerLaser = '^';
    char enemy = 'M';
    char enemyShielded = 'O';
    char enemyLaser = 'U';
    char explosion = 'X';

    int score = 0;
    int victory = 1;
    int laserReady = 1;
    int enemyReady = 0;
    int totalEnemies = 0;
    int currentEnemies = 0;
    int i, drop, enemySpeed;
    char direction, keyPress;

    srand((unsigned int)time(NULL));

    // Welcome screen
    printf("\n\n WELCOME TO THE GAME ! \n \n ");
    Sleep(1000);
    printf(" \n\n THE SPACE INVADER  \n \n ");
    Sleep(2500);
    printf(" \n\n YOUR OPERATING SYSTEM IS DEPENDING UPON YOU. \n \n");
    Sleep(2500);
    printf("    \n BEST OF LUCK YOU CHAMPION \n .");
    Sleep(1000);
    printf("\n \n PRESS ANY KEY TO START THE GAME .");
    getch();

    // Initialize world
    initializeWorld(world, sizey, sizex, &totalEnemies);
    world[sizey - 1][sizex / 2] = player;
    
    i = 1;
    direction = 'l';
    currentEnemies = totalEnemies;

    // Main game loop
    while (currentEnemies > 0 && victory) {

        drop = 0;
        enemySpeed = 1 + 10 * currentEnemies / totalEnemies;
        laserReady++;

        // Display world
        moveCursor(0, 0);
        displayWorld(world, sizey, sizex, score);

        // Enemy laser movement
        for (x = 0; x < sizex; x++) {
            for (y = sizey - 2; y >= 0; y--) {
                if (world[y][x] == enemyLaser && y + 1 < sizey) {
                    if (world[y + 1][x] != enemy && world[y + 1][x] != enemyShielded) {
                        world[y + 1][x] = enemyLaser;
                    }
                    world[y][x] = ' ';
                }
            }
        }

        // Laser & collision logic
        for (y = 0; y < sizey; y++) {
            for (x = 0; x < sizex; x++) {

                // Enemy shooting
                if ((i % 5) == 0 &&
                    (world[y][x] == enemy || world[y][x] == enemyShielded) &&
                    (rand() % 15) > 13)
                {
                    enemyReady = 1;
                    for (yi = y + 1; yi < sizey; yi++) {
                        if (world[yi][x] == enemy || world[yi][x] == enemyShielded) {
                            enemyReady = 0;
                            break;
                        }
                    }
                    if (enemyReady && y + 1 < sizey) {
                        world[y + 1][x] = enemyLaser;
                    }
                }

                // Player laser hits normal enemy
                if (world[y][x] == playerLaser && y > 0 && world[y - 1][x] == enemy) {
                    world[y][x] = ' ';
                    world[y - 1][x] = explosion;
                    currentEnemies--;
                    score += 50;
                }
                // Player laser hits shielded enemy
                else if (world[y][x] == playerLaser && y > 0 && world[y - 1][x] == enemyShielded) {
                    world[y][x] = ' ';
                    world[y - 1][x] = enemy;
                    currentEnemies--;
                    score += 50;
                }
                // Explosion disappears
                else if (world[y][x] == explosion) {
                    world[y][x] = ' ';
                }
                // Enemy laser hits player
                else if (world[y][x] == enemyLaser && y + 1 < sizey && world[y + 1][x] == player) {
                    world[y + 1][x] = explosion;
                    world[y][x] = ' ';
                    victory = 0;
                }
                // Move player laser upward
                else if (world[y][x] == playerLaser && y > 0 && world[y - 1][x] == ' ') {
                    world[y][x] = ' ';
                    world[y - 1][x] = playerLaser;
                }
            }
        }

        // Check enemy direction
        for (y = 0; y < sizey; y++) {
            if (world[y][0] == enemy || world[y][0] == enemyShielded) {
                direction = 'r';
                drop = 1;
                break;
            }
            if (world[y][sizex - 1] == enemy || world[y][sizex - 1] == enemyShielded) {
                direction = 'l';
                drop = 1;
                break;
            }
        }

        // Move enemies
        if (i % enemySpeed == 0) {
            if (direction == 'l') {
                for (x = 0; x < sizex - 1; x++) {
                    for (y = 0; y < sizey; y++) {
                        if (drop && y > 0 &&
                            (world[y - 1][x + 1] == enemy || world[y - 1][x + 1] == enemyShielded))
                        {
                            world[y][x] = world[y - 1][x + 1];
                            world[y - 1][x + 1] = ' ';
                        }
                        else if (!drop &&
                            (world[y][x + 1] == enemy || world[y][x + 1] == enemyShielded))
                        {
                            world[y][x] = world[y][x + 1];
                            world[y][x + 1] = ' ';
                        }
                    }
                }
            }
            else {
                for (x = sizex - 1; x > 0; x--) {
                    for (y = 0; y < sizey; y++) {
                        if (drop && y > 0 &&
                            (world[y - 1][x - 1] == enemy || world[y - 1][x - 1] == enemyShielded))
                        {
                            world[y][x] = world[y - 1][x - 1];
                            world[y - 1][x - 1] = ' ';
                        }
                        else if (!drop &&
                            (world[y][x - 1] == enemy || world[y][x - 1] == enemyShielded))
                        {
                            world[y][x] = world[y][x - 1];
                            world[y][x - 1] = ' ';
                        }
                    }
                }
            }

            // If any enemy reaches bottom, game over
            for (x = 0; x < sizex; x++) {
                if (world[sizey - 1][x] == enemy || world[sizey - 1][x] == enemyShielded) {
                    victory = 0;
                }
            }
        }

        // Player controls
        keyPress = ' ';
        if (kbhit()) {
            keyPress = getch();
        }

        // Move left
        if (keyPress == 'a' || keyPress == 'A') {
            for (x = 1; x < sizex; x++) {
                if (world[sizey - 1][x] == player) {
                    world[sizey - 1][x - 1] = player;
                    world[sizey - 1][x] = ' ';
                    break;
                }
            }
        }
        // Move right
        else if (keyPress == 'd' || keyPress == 'D') {
            for (x = sizex - 2; x >= 0; x--) {
                if (world[sizey - 1][x] == player) {
                    world[sizey - 1][x + 1] = player;
                    world[sizey - 1][x] = ' ';
                    break;
                }
            }
        }
        // Shoot
        else if ((keyPress == 'm' || keyPress == 'M') && laserReady > 2) {
            for (x = 0; x < sizex; x++) {
                if (world[sizey - 1][x] == player) {
                    world[sizey - 2][x] = playerLaser;
                    laserReady = 0;
                    break;
                }
            }
        }

        i++;
        Sleep(50);
    }

    // Game ending screen
    system("cls");
    printf("     SCORE:    %d\n", score);

    for (y = 0; y < sizey; y++) {
        printf("|");
        for (x = 0; x < sizex; x++) {
            printf("%c", world[y][x]);
        }
        printf("|\n");
    }

    Sleep(1000);
    system("cls");

    if (victory) {
        int bonus;
        printf("\n \n \n \n  CONGRATULATIONS! \n \n\n\n");
        Sleep(1000);
        printf("\n \n               Score: %d", score);
        Sleep(1000);
        bonus = totalEnemies * 20 - i;
        printf("\n \n  Bonus: %d", bonus);
        Sleep(1000);
        printf("\n \n  Total Score: %d", score + bonus);
        printf("\n \n   Well done");
        Sleep(1000);
        printf(", Hero.");
        Sleep(1000);
    }
    else {
        printf("\n \n  You have failed.");
        Sleep(1000);
        printf("\n \n \n Windows is doomed.");
        Sleep(1000);
        printf("\n \n   Final Score: %d", score);
    }

    printf("\n\n Press any key to exit...");
    getch();
    
    return 0;
}

// Function to initialize the game world
void initializeWorld(char world[][40], int sizey, int sizex, int* totalEnemies) {
    int x, y;
    *totalEnemies = 0;
    
    for (y = 0; y < sizey; y++) {
        for (x = 0; x < sizex; x++) {
            if ((y + 1) % 2 == 0 && y < 7 && x > 4 && x < sizex - 5 && x % 2 == 0) {
                world[y][x] = 'M'; // enemy
                (*totalEnemies)++;
            }
            else if ((y + 1) % 2 == 0 && y >= 7 && y < 9 && x > 4 && x < sizex - 5 && x % 2 == 0) {
                world[y][x] = 'O'; // enemyShielded
                (*totalEnemies) += 2;
            }
            else {
                world[y][x] = ' ';
            }
        }
    }
}

// Function to display the game world
void displayWorld(char world[][40], int sizey, int sizex, int score) {
    int x, y;
    printf("     SCORE:    %d\n", score);
    printf("     CONTROLS: [A] MOVE LEFT  [D] MOVE RIGHT   [M] SHOOT \n");

    for (y = 0; y < sizey; y++) {
        printf("|");
        for (x = 0; x < sizex; x++) {
            printf("%c", world[y][x]);
        }
        printf("|\n");
    }
}

// Function to move cursor
void moveCursor(int x, int y) {
    COORD cursorPosition;
    cursorPosition.X = x;
    cursorPosition.Y = y;
    SetConsoleCursorPosition(GetStdHandle(STD_OUTPUT_HANDLE), cursorPosition);
}
