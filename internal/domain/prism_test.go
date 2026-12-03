package domain

import (
	"math"
	"testing"
)

func TestThePrismIsTheMeasuredLengthWidthAndThickness(t *testing.T) {
	prism := Measurement{Length: 60, Width: 40, Thickness: 20, Feret: 61}.Prism()
	if prism != (Prism{Length: 60, Width: 40, Thickness: 20}) {
		t.Errorf("got %+v", prism)
	}
}

func TestThePrismVolumeIsInCubicMillimetresAndCentimetres(t *testing.T) {
	prism := Prism{Length: 61.23, Width: 40.5, Thickness: 19.875}
	if math.Abs(prism.Volume()-49286.3231) > 0.001 {
		t.Errorf("volume: got %v mm³", prism.Volume())
	}
	if math.Abs(prism.VolumeCM3()-49.2863231) > 0.000001 {
		t.Errorf("volume: got %v cm³", prism.VolumeCM3())
	}
}

func TestAnEmptyPrismHasNoVolume(t *testing.T) {
	if volume := (Prism{}).Volume(); volume != 0 {
		t.Errorf("got %v", volume)
	}
}
