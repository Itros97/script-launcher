package components

import (
	"math"
	"testing"

	"github.com/akrck02/go-renderer/draw2d"

	"github.com/Itros97/script-launcher/internal/domain"
)

func TestTheBoxShowsNineEdgesAndHidesTheFarBottomCorner(t *testing.T) {
	edges := prismEdges(domain.Prism{Length: 60, Width: 40, Thickness: 20})
	if len(edges) != 9 {
		t.Fatalf("got %d edges", len(edges))
	}
	hidden := project(prismCorner{0, 0, 0})
	for _, edge := range edges {
		if edge[0] == hidden || edge[1] == hidden {
			t.Errorf("edge %v reaches the hidden corner", edge)
		}
	}
}

func TestTheBoxKeepsThePieceProportions(t *testing.T) {
	var path draw2d.Path
	for _, edge := range prismEdges(domain.Prism{Length: 60, Width: 40, Thickness: 20}) {
		path.MoveTo(edge[0].X, edge[0].Y)
		path.LineTo(edge[1].X, edge[1].Y)
	}
	bounds := path.Bounds()
	wantWidth := (60 + 40) * math.Cos(math.Pi/6)
	wantHeight := (60+40)*math.Sin(math.Pi/6) + 20
	if math.Abs(float64(bounds.Width)-wantWidth) > 0.01 || math.Abs(float64(bounds.Height)-wantHeight) > 0.01 {
		t.Errorf("got %v × %v, want %v × %v", bounds.Width, bounds.Height, wantWidth, wantHeight)
	}
}

func TestAnEmptyPrismDrawsNoEdges(t *testing.T) {
	for _, prism := range []domain.Prism{{}, {Length: 10, Width: 5}} {
		if edges := prismEdges(prism); len(edges) != 0 {
			t.Errorf("%+v: got %d edges", prism, len(edges))
		}
	}
}
