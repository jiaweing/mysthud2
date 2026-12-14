"resource/ui/wavestatuspanel.res"
{
	"Background"
	{
		"ControlName"			"ScalableImagePanel"
		"fieldName"				"Background"
		"xpos"					"9999"
		"ypos"					"9999"
		"zpos"					"-1"
		"wide"					"200"
		"tall"					"35"
		"autoResize"			"0"
		"pinCorner"				"0"
		"visible"				"0"
		"enabled"				"0"
		"image"					"../HUD/tournament_panel_brown"

		"src_corner_height"		"22"
		"src_corner_width"		"22"
		"draw_corner_width"		"0"
		"draw_corner_height"	"0"
	}

	"WaveCountLabel"
	{
		"ControlName"			"CExLabel"
		"fieldName"				"WaveCountLabel"
		"font"					"Cerbetica14"
		"fgcolor"				"TanLight"
		"xpos"					"c-123"
		"ypos"					"5"
		"zpos"					"3"
		"wide"					"70"
		"tall"					"15"
		"visible"				"1"
		"enabled"				"1"
		"textAlignment"			"east"
		"allcaps"				"1"
		"labelText"				"%wave_count%"
	}

	"WaveCountLabelShadow"
	{
		"ControlName"			"CExLabel"
		"fieldName"				"WaveCountLabelShadow"
		"font"					"Cerbetica14"
		"fgcolor"				"TransparentBlack"
		"xpos"					"-1"
		"ypos"					"-1"
		"zpos"					"3"
		"wide"					"70"
		"tall"					"15"
		"visible"				"1"
		"enabled"				"1"
		"textAlignment"			"east"
		"allcaps"				"1"
		"labelText"				"%wave_count%"
		"pin_to_sibling"		"WaveCountLabel"
	}

	"SeparatorBar"
	{
		"ControlName"			"Panel"
		"fieldName"				"SeparatorBar"
		"xpos"					"0"
		"ypos"					"0"
		"zpos"					"3"
		"wide"					"1"
		"tall"					"30"
		"visible"				"0"
		"enabled"				"1"
		"scaleImage"			"1"
		"PaintBackgroundType"	"2"
		"bgcolor_override"		"TanLight"

		if_verbose
		{
			"visible"			"1"
		}
	}

	"SupportLabel"
	{
		"ControlName"			"CExLabel"
		"fieldName"				"SupportLabel"
		"font"					"Cerbetica14Shadow"
		"fgcolor"				"TanLight"
		"xpos"					"55"
		"ypos"					"6"
		"zpos"					"3"
		"wide"					"60"
		"tall"					"15"
		"visible"				"0"
		"enabled"				"1"
		"textAlignment"			"west"
		"labelText"				"#TF_MVM_Support"

		if_verbose
		{
			"visible"			"1"
		}
	}

	// Plain white fill. "white" is the game's own solid white image.
	"ProgressBar"
	{
		"ControlName"			"ScalableImagePanel"
		"fieldName"				"ProgressBar"
		"xpos"					"c-44"
		"ypos"					"8"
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
		"xpos"					"c-44"
		"ypos"					"8"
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
		"xpos"					"c-44"
		"ypos"					"8"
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
