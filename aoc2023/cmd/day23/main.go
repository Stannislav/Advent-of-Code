package main

import (
	"fmt"
	"os"
	"strings"
)

func main() {
	inputBytes, _ := os.ReadFile("input/23t.txt")
	input := strings.TrimSpace(string(inputBytes))

	// Parse input
	fmt.Println(input)
	Map := strings.Split(input, "\n")
	seen := make(map[Vec]bool)

	step := func(pos Vec) []Vec {
		var result []Vec
		for _, dir := range []Vec{{0, 1}, {0, -1}, {1, 0}, {-1, 0}} {
			nxt := pos.Add(dir)
			if nxt.X < 0 || nxt.X >= len(Map) || nxt.Y < 0 || nxt.Y >= len(Map[0]) {
				continue
			}
			if !seen[nxt] && Map[nxt.X][nxt.Y] != '#' {
				result = append(result, nxt)
			}
		}
		return result
	}

	dirs := map[rune]Vec{
		'v': {1, 0},
		'^': {-1, 0},
		'>': {0, 1},
		'<': {0, -1},
	}

	trace := func(v Vec) (Vec, int, int) {
		seen[v] = true
		nxt := step(v)
		length := 0
		dir := 0
		for len(nxt) == 1 {
			length++
			w := nxt[0]

			if c := rune(Map[w.X][w.Y]); c != '.' {
				if dirs[c] == w.Sub(v) {
					dir = 1
				} else if dirs[c] == v.Sub(w) {
					dir = -1
				} else {
					panic(fmt.Sprintf("bad direction: %c, %v, %v", c, v, w))
				}
			}

			v = w
			seen[v] = true
			nxt = step(nxt[0])
		}
		return v, length, dir
	}

	q := []Vec{{0, 1}}
	for len(q) > 0 {
		v := q[0]
		q = q[1:]
		if seen[v] {
			continue
		}
		end, length, dir := trace(v)
		fmt.Println("traced", v, "got end", end, "length", length, "dir", dir)
		for _, n := range step(end) {
			q = append(q, n)
		}
	}

	seen = make(map[Vec]bool)
	var vertices []Vec
	for i := 0; i < len(Map); i++ {
		for j := 0; j < len(Map[0]); j++ {
			if Map[i][j] != '#' {
				if len(step(Vec{i, j})) != 2 {
					vertices = append(vertices, Vec{i, j})
					fmt.Println(i, j, string(Map[i][j]))
				}
			}
		}
	}
	start := func() Vec {
		for _, v := range vertices {
			if v.X == 0 {
				return v
			}
		}
		panic("no start")
	}()
	end := func() Vec {
		for _, v := range vertices {
			if v.X == len(Map)-1 {
				return v
			}
		}
		panic("no end")
	}()
	fmt.Println(vertices, start, end)

	step2 := func(pos Vec) []Vec {
		var result []Vec
		for _, dir := range []Vec{{0, 1}, {0, -1}, {1, 0}, {-1, 0}} {
			nxt := pos.Add(dir)
			if nxt.X < 0 || nxt.X >= len(Map) || nxt.Y < 0 || nxt.Y >= len(Map[0]) {
				continue
			}
			result = append(result, nxt)
		}
		return result
	}
	sn := make(map[Vec]bool)
	fmt.Println(dfs(start, Map, sn))
}

func step2(pos Vec, Map []string) []Vec {
	var result []Vec
	for _, dir := range []Vec{{0, 1}, {0, -1}, {1, 0}, {-1, 0}} {
		nxt := pos.Add(dir)
		if nxt.X < 0 || nxt.X >= len(Map) || nxt.Y < 0 || nxt.Y >= len(Map[0]) {
			continue
		}
		result = append(result, nxt)
	}
	return result
}

func dfs(v Vec, Map []string, seen map[Vec]bool) (lengths []int) {
	if v.X == len(Map)-1 {
		return []int{0}
	}
	seenHere := map[Vec]bool{v: true}
	seen[v] = true
	var nxt []Vec
	for _, w := range step2(v, Map) {
		if Map[w.X][w.Y] != '#' && !seen[w] {
			nxt = append(nxt, w)
		}
	}

	if len(nxt)

	for _, dir := range []Vec{{0, 1}, {0, -1}, {1, 0}, {-1, 0}} {
		nxt := v.Add(dir)
		if nxt.X < 0 || nxt.X >= len(Map) || nxt.Y < 0 || nxt.Y >= len(Map[0]) {
			continue
		}
		if Map[nxt.X][nxt.Y] != '#' {
			continue
		}
		for _, length := range dfs(nxt, Map, seen) {
			lengths = append(lengths, length+1)
		}
	}
	seen[v] = false
	return
}

type Vec struct {
	X, Y int
}

type Edge struct {
	from, to Vec
}

func (v Vec) Add(w Vec) Vec {
	return Vec{v.X + w.X, v.Y + w.Y}
}

func (v Vec) Sub(w Vec) Vec {
	return Vec{v.X - w.X, v.Y - w.Y}
}

type Node struct {
	pos   Vec
	links map[*Node]int
}

func NewNode(x, y int) *Node {
	return &Node{
		pos:   Vec{x, y},
		links: make(map[*Node]int),
	}
}
