"resource/ui/mvmvictorycontainer.res"
{
	"Background"
	{
		"ControlName"	"EditablePanel"
		"fieldName"		"Background"
		"xpos"			"0"
		"ypos"			"0"
		"zpos"			"-2"
		"wide"			"f0"
		"tall"			"480"
		"visible"		"1"
		"bgcolor_override"		"20 20 20 245"
	}

	// mysthud: way out of the black "mission complete" screen.
	// Some players get stuck on the dark background with no result panel and no button.
	// This button sits behind the result panels, so it only shows when they are missing,
	// and runs the same "done" command as the normal button.
	// Same fix budhud ships (credit Fellen, huds.tf discord).
	"FallbackCloseButton"
	{
		"ControlName"	"CExButton"
		"fieldName"		"FallbackCloseButton"
		"xpos"			"c-53"
		"ypos"			"c-13"
		"zpos"			"-1"
		"wide"			"106"
		"tall"			"25"
		"autoResize"	"0"
		"pinCorner"		"0"
		"visible"		"1"
		"enabled"		"1"
		"tabPosition"	"0"
		"labelText"		"#DoneButton"
		"font"			"HudFontSmallBold"
		"textAlignment"	"center"
		"dulltext"		"0"
		"brighttext"	"0"
		"default"		"1"
		"Command"		"done"
		"sound_depressed"	"UI/buttonclick.wav"
		"sound_released"	"UI/buttonclickrelease.wav"

		"defaultBgColor_override"	"TransparentBlack"
		"armedBgColor_override"		"HudBlack"
		"depressedBgColor_override"	"TransparentBlack"
		"selectedBgColor_override"	"HudBlack"

		"defaultFgColor_override"	"TanLight"
		"armedFgColor_override"		"TanDark"
		"depressedFgColor_override"	"TanLight"
		"selectedFgColor_override"	"TanDark"
	}

	"BannerContainer"
	{
		"ControlName"	"EditablePanel"
		"fieldName"		"BannerContainer"
		"xpos"			"c-300"
		"ypos"			"20"
		"wide"			"600"
		"tall"			"50"
		"visible"		"1"
		"enabled"		"1"

		"BannerImage"
		{
			"ControlName"	"ScalableImagePanel"
			"fieldName"		"BannerImage"
			"xpos"			"0"
			"ypos"			"0"
			"wide"			"600"
			"tall"			"50"
			"visible"		"1"
			"enabled"		"1"
			"image"			"mvm/smallbanner"
			"scaleImage"    "1"

			"src_corner_height"	"40"				// pixels inside the image
			"src_corner_width"	"40"

			"draw_corner_width"	"10"				// screen size of the corners ( and sides ), proportional
			"draw_corner_height" 	"10"
		}

		"BannerTextDropShadow"
		{
			"ControlName"	"CExLabel"
			"fieldName"		"BannerTextDropShadow"
			"font"			"HudFontBiggerBold"
			"labelText"		"#TF_MVM_Victory_Complete"
			"textAlignment" "center"
			"xpos"			"2"
			"ypos"			"2"
			"wide"			"600"
			"tall"			"35"
			"fgcolor"		"0 0 0 255"
		}

		"BannerText"
		{
			"ControlName"	"CExLabel"
			"fieldName"		"BannerTextDropShadow"
			"font"			"HudFontBiggerBold"
			"labelText"		"#TF_MVM_Victory_Complete"
			"textAlignment" "center"
			"xpos"			"0"
			"ypos"			"0"
			"wide"			"600"
			"tall"			"35"
			"fgcolor"		"tanlight"
		}
	}

	"VictoryPanelNormal"
	{
		"ControlName"		"CVictoryPanel"
		"fieldName"			"VictoryPanelNormal"
		"xpos"				"0"
		"ypos"				"0"
		"wide"				"f0"
		"tall"				"480"
		"visible"			"0"
		"enabled"			"1"
	}

	"VictoryPanelMannUp"
	{
		"ControlName"		"CMvMVictoryMannUpPanel"
		"fieldName"			"VictoryPanelMannUp"
		"xpos"				"0"
		"ypos"				"20"
		"zpos"				"50"
		"wide"				"f0"
		"tall"				"480"
		"visible"			"0"
		"enabled"			"1"
	}
}
