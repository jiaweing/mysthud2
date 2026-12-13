// mysthud option: A smaller scoreboard, good for 6v6 or Prolander.
// Built by tools/customizations.py from rayshud's "Minimal Scoreboard" variant, as the keys that
// differ from scoreboard-base.res. Do not edit by hand: it is rebuilt on every update.
// To switch it on, move this file into #customizations/_enabled (and back out to switch it off).
"resource/ui/scoreboard.res"
{
	"scores"
	{
		"medal_column_width"		"18"
		"class_width"				"15"
	}

	"BlueScoreBG"
	{
		"ypos"		"250"
	}

	"BlueTeamName"
	{
		"font"		"HudFontMediumBig"
	}

	"RedTeamName"
	{
		"font"		"HudFontMediumBig"
	}

	"MapName"
	{
		"fieldName"				"MapName"
		"font"					"HudFontMediumSmallBold"
		"textAlignment"			"west"
		"xpos"					"5"
		"ypos"					"5"
		"tall"					"20"
		"allcaps"				"1"
		"pin_to_sibling"		"mysthud_unpinned"

		"if_mvm"
		{
			"textAlignment"		"west"
		}
	}

	"ServerLabel"
	{
		"textAlignment"			"west"
		"allcaps"				"1"
		"pin_to_sibling"		"MapName"

		"if_mvm"
		{
			"textAlignment"		"west"
		}
	}

	"ServerTimeValue"
	{
		"font"						"HudFontSmall"
		"xpos"						"0"
		"ypos"						"0"
		"wide"						"540"
		"tall"						"15"
		"allcaps"					"1"
		"pin_to_sibling"			"BlueScoreBG"
		"pin_corner_to_sibling"		"PIN_BOTTOMLEFT"
		"pin_to_sibling_corner"		"PIN_TOPLEFT"

		"if_mvm"
		{
			"textAlignment"		"center"
			"xpos"				"0"
			"ypos"				"0"
		}
	}

	"Spectators"
	{
		"textAlignment"			"west"
		"ypos"					"0"
		"pin_to_sibling"		"ServerLabel"

		"if_mvm"
		{
			"ypos"		"0"
		}
	}

	"SpectatorsInQueue"
	{
		"textAlignment"		"west"
		"ypos"				"0"
	}

	"BluePlayerList"
	{
		"ypos"		"275"
	}

	"RedPlayerList"
	{
		"ypos"		"275"

		"labelText"
		{
			"wide"		"0"
			"false"		"270"
		}
	}

	"ClassImage"
	{
		"ypos"					"-30"
		"pin_to_sibling"		"RedPlayerList"
	}

	"classmodelpanel"
	{
		"ypos"						"50"
		"pin_to_sibling"			"RedPlayerList"
		"pin_corner_to_sibling"		"PIN_TOPLEFT"
		"pin_to_sibling_corner"		"PIN_TOPRIGHT"
	}

	"SideBG"
	{
		"visible"		"1"
	}

	"LocalPlayerStatsPanel"
	{
		"wide"						"150"
		"tall"						"190"
		"pin_to_sibling"			"SideBG"
		"pin_corner_to_sibling"		"PIN_TOPLEFT"
		"pin_to_sibling_corner"		"PIN_TOPLEFT"

		"KillsLabel"
		{
			"xpos"		"70"
			"ypos"		"-10"
		}

		"AssistsLabel"
		{
			"xpos"		"40"
			"ypos"		"50"
		}

		"DestructionLabel"
		{
			"xpos"		"9999"
		}

		"CapturesLabel"
		{
			"xpos"		"9999"
		}

		"DefensesLabel"
		{
			"xpos"		"9999"
		}

		"DominationLabel"
		{
			"xpos"		"9999"
		}

		"RevengeLabel"
		{
			"pin_to_sibling"		"DefensesLabel"
		}

		"HealingLabel"
		{
			"pin_to_sibling"		"AssistsLabel"
		}

		"InvulnLabel"
		{
			"xpos"		"9999"
		}

		"TeleportsLabel"
		{
			"xpos"						"0"
			"pin_to_sibling"			"HealingLabel"
			"pin_corner_to_sibling"		"PIN_TOPLEFT"
			"pin_to_sibling_corner"		"PIN_BOTTOMLEFT"
		}

		"BonusLabel"
		{
			"xpos"		"9999"
		}

		"SupportLabel"
		{
			"xpos"						"0"
			"ypos"						"1"
			"pin_to_sibling"			"BackstabsLabel"
			"pin_to_sibling_corner"		"PIN_BOTTOMLEFT"
		}
	}

	"Gradient"
	{
		"visible"		"0"
		"enabled"		"0"
	}
}
