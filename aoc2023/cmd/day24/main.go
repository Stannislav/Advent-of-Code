package main

import (
	"fmt"
	"math"
	"os"
	"regexp"
	"strconv"
	"strings"
)

func main() {
	inputBytes, _ := os.ReadFile("input/24t.txt")
	input := strings.TrimSpace(string(inputBytes))

	// Parse input
	var pos []Vec
	var dir []Vec
	re := regexp.MustCompile(`-?\d+`)
	for _, line := range strings.Split(input, "\n") {
		match := re.FindAllString(line, -1)
		var numbers []float64
		for _, s := range match {
			x, _ := strconv.Atoi(s)
			numbers = append(numbers, float64(x))
		}
		pos = append(pos, Vec{numbers[0], numbers[1], numbers[2]})
		dir = append(dir, Vec{numbers[3], numbers[4], numbers[5]})
	}
	//fmt.Println(pos, dir)

	// Part1
	part1 := 0
	lo := 200_000_000_000_000.0
	hi := 400_000_000_000_000.0
	for i := 0; i < len(pos); i++ {
		for j := i + 1; j < len(pos); j++ {
			p, err := intersect(pos[i], pos[j], dir[i], dir[j])
			if err == nil && p.X >= lo && p.X <= hi && p.Y >= lo && p.Y <= hi {
				part1++
			}
		}
	}
	fmt.Println("Part 1:", part1)

	// Part2
	/*
				1. Choose three non-collinear trajectories.
				2. The first two form a plane through which the hailstone passes.
				3. The third trajectory intersects this plane in one point.
				4. That's the point of collision with the hailstone.
				5. Repeat this with a fourth trajectory to get a second collision point.
				6. The two points determine the direction of the hailstone:
		                v0 = (p2 - p1) / (t2 - t1)
			            p0 = p1 - v0 * t1
						p(t) = p0 + v0 * t
				7. (optional) Find the all collision points and times.
				8. (optional) Verify that all collision points have integer coordinates.
	*/

	// Choose three non-collinear trajectories.
	i, j, k := 0, 1, 2
	for ; k < len(pos); k++ {
		if det(pos[i], pos[j], pos[k]) != 0 {
			break
		}
	}
	p1, p2, p3 := pos[i], pos[j], pos[k]
	v1, v2, v3 := dir[i], dir[j], dir[k]
	fmt.Println(det(p1, p2, p3), v1, v2, v3)

	// The third trajectory intersects this plane in one point.
	// Find the plain's normal vector
	n := p1.Cross(p2)
	n = n.Times(1 / n.Norm())
	fmt.Println(n)
	// Find the intersection point.
	// First, find the distance from the origin to the plane.
	d := n.Dot(p1.Sub(p3))
	fmt.Println(d)
	dv := p1.Sub(p3)
	fmt.Println(p3.Add(dv.Times(1/dv.Norm()).Times(d)), p1)
}

func det(v1, v2, v3 Vec) float64 {
	return v1.X*v2.Y*v3.Z + v2.X*v3.Y*v1.Z + v3.X*v1.Y*v2.Z - v1.X*v3.Y*v2.Z - v3.X*v2.Y*v1.Z - v2.X*v1.Y*v3.Z
}

func intersect(p1, p2, v1, v2 Vec) (Vec, error) {
	/*
		Solving the system of equations:

			p1 + t1*v1 = p2 + t2*v2

		Gives:

			t1 = (det(p2, v2) - det(p1, v2)) / det(v1, v2)
			t2 = (det(p1, v1) - det(p2, v1)) / det(v2, v1)
	*/
	dv := det2d(v1, v2)
	if dv == 0 {
		return Vec{}, fmt.Errorf("no intersection")
	}

	t1 := (det2d(p2, v2) - det2d(p1, v2)) / dv
	t2 := -(det2d(p1, v1) - det2d(p2, v1)) / dv

	if t1 < 0 || t2 < 0 {
		return Vec{}, fmt.Errorf("intersection in the past")
	}

	return Vec{
		X: p1.X + t1*v1.X,
		Y: p1.Y + t1*v1.Y,
	}, nil
}

type Vec struct {
	X, Y, Z float64
}

func det2d(v1, v2 Vec) float64 {
	return v1.X*v2.Y - v1.Y*v2.X
}

func (v Vec) Dot(w Vec) float64 {
	return v.X*w.X + v.Y*w.Y + v.Z*w.Z
}

func (v Vec) Norm() float64 {
	return math.Sqrt(v.X*v.X + v.Y*v.Y + v.Z*v.Z)
}

func (v Vec) Cross(w Vec) Vec {
	return Vec{
		X: v.Y*w.Z - v.Z*w.Y,
		Y: v.Z*w.X - v.X*w.Z,
		Z: v.X*w.Y - v.Y*w.X,
	}
}

func (v Vec) Add(w Vec) Vec {
	return Vec{
		X: v.X + w.X,
		Y: v.Y + w.Y,
		Z: v.Z + w.Z,
	}
}

func (v Vec) Sub(w Vec) Vec {
	return Vec{
		X: v.X - w.X,
		Y: v.Y - w.Y,
		Z: v.Z - w.Z,
	}
}

func (v Vec) Times(k float64) Vec {
	return Vec{
		X: v.X * k,
		Y: v.Y * k,
		Z: v.Z * k,
	}
}
