"resource/ui/tankprogressbar.res"
{
	"TankProgressBar"
	{
		"ControlName"			"CTankProgressBar"
		"fieldName"				"TankProgressBar"
		"xpos"					"0"
		"ypos"					"0"
		"zpos"					"3"
		"wide"					"180"
		"tall"					"18"
		"width_spacer"			"0"
		"visible"				"0"
		"enabled"				"1"
	}

	"TankImage"
	{
		"ControlName"			"CTFImagePanel"
		"fieldName"				"TankImage"
		"xpos"					"5"
		"ypos"					"0"
		"zpos"					"3"
		"wide"					"18"
		"tall"					"18"
		"visible"				"1"
		"enabled"				"1"
		"image"					"../hud/leaderboard_class_tank"
		"scaleImage"			"1"
	}

	// Plain white fill. "white" is the game's own solid white image.
	"ProgressBar"
	{
		"ControlName"			"ScalableImagePanel"
		"fieldName"				"ProgressBar"
		"xpos"					"30"
		"ypos"					"5"
		"zpos"					"3"
		"wide"					"142"
		"tall"					"8"
		"visible"				"1"
		"enabled"				"1"
		"image"					"white"

		"src_corner_height"		"0"
		"src_corner_width"		"0"
		"draw_corner_width"		"0"
		"draw_corner_height"	"0"
	}

	// The game resizes this panel with the bar, so it stays in the file, hidden.
	"ProgressBarBG"
	{
		"ControlName"			"ScalableImagePanel"
		"fieldName"				"ProgressBarBG"
		"xpos"					"30"
		"ypos"					"5"
		"zpos"					"1"
		"wide"					"142"
		"tall"					"8"
		"visible"				"0"
		"enabled"				"0"
		"image"					"white"

		"src_corner_height"		"0"
		"src_corner_width"		"0"
		"draw_corner_width"		"0"
		"draw_corner_height"	"0"
	}

	// Plain dark strip behind the bar, shows how much is gone.
	"ProgressBarBG2"
	{
		"ControlName"			"ImagePanel"
		"fieldName"				"ProgressBarBG2"
		"xpos"					"30"
		"ypos"					"5"
		"zpos"					"2"
		"wide"					"142"
		"tall"					"8"
		"autoResize"			"0"
		"pinCorner"				"0"
		"visible"				"1"
		"enabled"				"1"
		"fillcolor"				"0 0 0 200"
	}
}
