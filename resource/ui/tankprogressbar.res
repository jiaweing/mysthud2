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
		"image"					"../HUD/tournament_panel_blu"

		"src_corner_height"		"22"
		"src_corner_width"		"22"
		"draw_corner_width"		"0"
		"draw_corner_height"	"0"
	}

	"ProgressBarBG"
	{
		"ControlName"			"ScalableImagePanel"
		"fieldName"				"ProgressBarBG"
		"xpos"					"26"
		"ypos"					"2"
		"zpos"					"1"
		"wide"					"150"
		"tall"					"15"
		"visible"				"1"
		"enabled"				"1"
		"image"					"../HUD/tournament_panel_black"

		"src_corner_height"		"22"
		"src_corner_width"		"22"
		"draw_corner_width"		"5"
		"draw_corner_height"	"5"
	}
}
