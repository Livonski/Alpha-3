from bearlibterminal import terminal

WIDTH  = 80
HEIGHT = 40

terminal.open()
terminal.set(f"window: size={WIDTH}x{HEIGHT}, title=Alpha-3")

x = WIDTH  // 2
y = HEIGHT // 2

while True:
    terminal.clear()

    terminal.color("white")
    terminal.print(1, 1, "Hello world")

    terminal.color("yellow")
    terminal.put(x, y, "@")

    terminal.refresh()

    key = terminal.read()

    if key in (terminal.TK_CLOSE, terminal.TK_ESCAPE):
        break
    elif key == terminal.TK_UP:
        y -= 1
    elif key == terminal.TK_DOWN:
        y += 1
    elif key == terminal.TK_LEFT:
        x -= 1
    elif key == terminal.TK_RIGHT:
        x += 1
        
    
terminal.close()