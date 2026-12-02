package components

import (
	"math"

	"github.com/akrck02/go-renderer/draw2d"
	ui "github.com/akrck02/go-ui"

	"github.com/Itros97/script-launcher/internal/domain"
)

// prismLineWidth is how thick the box's edges are drawn, in pixels.
const prismLineWidth = 1.5

// prismLabelSize is the size of the letters that name the box's sides.
const prismLabelSize = 11

// Isometric axes: the length goes down to the right, the width down to the left, the thickness up.
var (
	isoCos = float32(math.Cos(math.Pi / 6))
	isoSin = float32(math.Sin(math.Pi / 6))
)

// prismCorner is a corner of the box, in millimetres along its length, width and thickness.
type prismCorner struct{ x, y, z float64 }

// prismLabel is a letter naming a side, and where it goes in the drawing's units.
type prismLabel struct {
	text  string
	at    draw2d.Point
	shift draw2d.Point // in pixels, to keep the letter off the edge
}

// PrismDrawing draws a measured piece's minimum prism as a box in isometric view, with its sides
// in proportion and named L, A and E. Keep it between frames: its line is drawn again only when
// the prism changes.
type PrismDrawing struct {
	path  draw2d.Path
	prism domain.Prism
}

// Draw adds the box, fitted inside width × height and centred; an empty prism draws an empty box.
func (drawing *PrismDrawing) Draw(context *ui.Context, prism domain.Prism, width, height float32) {
	if prism != drawing.prism {
		drawing.rebuild(prism)
	}
	ink, soft := context.Theme.Primary, context.Theme.InkSoft
	context.Paint(ui.Layout{Width: ui.Fixed(width), Height: ui.Fixed(height)}, func(area draw2d.Rectangle, list *draw2d.List) {
		bounds := drawing.path.Bounds()
		if bounds.Width <= 0 || bounds.Height <= 0 {
			return
		}
		margin := float32(prismLabelSize)
		scale := min((area.Width-2*margin)/bounds.Width, (area.Height-2*margin)/bounds.Height)
		left := area.X + (area.Width-bounds.Width*scale)/2 - bounds.X*scale
		top := area.Y + (area.Height-bounds.Height*scale)/2 - bounds.Y*scale
		list.Stroke(&drawing.path, left, top, scale, prismLineWidth, ink)
		for _, label := range prismLabels(prism) {
			x, y := left+label.at.X*scale+label.shift.X, top+label.at.Y*scale+label.shift.Y
			list.Text(label.text, x-prismLabelSize/3, y+prismLabelSize/3, prismLabelSize, draw2d.Medium, soft)
		}
	})
}

// rebuild draws the box's visible edges into the path, in millimetres.
func (drawing *PrismDrawing) rebuild(prism domain.Prism) {
	drawing.path, drawing.prism = draw2d.Path{}, prism
	for _, edge := range prismEdges(prism) {
		drawing.path.MoveTo(edge[0].X, edge[0].Y)
		drawing.path.LineTo(edge[1].X, edge[1].Y)
	}
}

// prismEdges are the nine edges of the box seen from above and in front, projected; the three
// that meet at the far bottom corner are hidden. An empty prism has none.
func prismEdges(prism domain.Prism) [][2]draw2d.Point {
	l, a, e := prism.Length, prism.Width, prism.Thickness
	if l <= 0 || a <= 0 || e <= 0 {
		return nil
	}
	corners := [][2]prismCorner{
		{{0, 0, e}, {l, 0, e}}, {{l, 0, e}, {l, a, e}}, {{l, a, e}, {0, a, e}}, {{0, a, e}, {0, 0, e}}, // top
		{{l, 0, 0}, {l, 0, e}}, {{l, a, 0}, {l, a, e}}, {{0, a, 0}, {0, a, e}}, // upright
		{{l, 0, 0}, {l, a, 0}}, {{l, a, 0}, {0, a, 0}}, // bottom, in front
	}
	edges := make([][2]draw2d.Point, len(corners))
	for index, edge := range corners {
		edges[index] = [2]draw2d.Point{project(edge[0]), project(edge[1])}
	}
	return edges
}

// prismLabels name the length, width and thickness beside one edge of each, outside the box.
func prismLabels(prism domain.Prism) []prismLabel {
	l, a, e := prism.Length, prism.Width, prism.Thickness
	return []prismLabel{
		{"L", project(prismCorner{l / 2, a, 0}), draw2d.Point{X: -7, Y: 7}},
		{"A", project(prismCorner{l, a / 2, 0}), draw2d.Point{X: 7, Y: 7}},
		{"E", project(prismCorner{l, 0, e / 2}), draw2d.Point{X: 9, Y: 0}},
	}
}

// project places a corner of the box in the drawing, y growing downwards.
func project(corner prismCorner) draw2d.Point {
	x, y, z := float32(corner.x), float32(corner.y), float32(corner.z)
	return draw2d.Point{X: (x - y) * isoCos, Y: (x+y)*isoSin - z}
}
