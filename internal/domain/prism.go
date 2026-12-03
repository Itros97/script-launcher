package domain

// mm3PerCM3 is how many cubic millimetres a cubic centimetre holds.
const mm3PerCM3 = 1000

// Prism is the smallest box that holds a piece, as calibre3d measures it: the minimum-area
// rectangle around its footprint (length × width) raised to its thickness, in millimetres.
type Prism struct {
	Length    float64
	Width     float64
	Thickness float64
}

// Prism returns the box calibre3d fitted around the measured piece.
func (measurement Measurement) Prism() Prism {
	return Prism{Length: measurement.Length, Width: measurement.Width, Thickness: measurement.Thickness}
}

// Volume is the box's volume in cubic millimetres.
func (prism Prism) Volume() float64 { return prism.Length * prism.Width * prism.Thickness }

// VolumeCM3 is the box's volume in cubic centimetres, the size people picture for a stone.
func (prism Prism) VolumeCM3() float64 { return prism.Volume() / mm3PerCM3 }
