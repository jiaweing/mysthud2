// mysthud option: rayshud's alternate game mode picker. Enable all three *-alternate files of this group together.
// Built by tools/customizations.py from rayshud's "Alternate Mode Selection" variant, as the keys that
// differ from matchmakingplaylist-base.res. Do not edit by hand: it is rebuilt on every update.
// To switch it on, move this file into #customizations/_enabled (and back out to switch it off).
"resource/ui/matchmakingdashboardcasualcriteria.res"
{
	"EventEntry"
	{
		"wide"		"140"
	}

	"CasualEntry"
	{
		"xpos"						"r165"
		"ypos"						"5"
		"tall"						"50"
		"wide"						"140"
		"proportionaltoparent"		"0"
	}

	"CompetitiveEntry"
	{
		"xpos"						"5"
		"ypos"						"0"
		"tall"						"50"
		"wide"						"140"
		"proportionaltoparent"		"0"
		"pin_corner_to_sibling"		"PIN_TOPRIGHT"
		"pin_to_sibling_corner"		"PIN_TOPLEFT"
	}

	"MvMEntry"
	{
		"xpos"						"5"
		"ypos"						"0"
		"tall"						"50"
		"wide"						"140"
		"proportionaltoparent"		"0"
		"pin_corner_to_sibling"		"PIN_TOPRIGHT"
		"pin_to_sibling_corner"		"PIN_TOPLEFT"
	}

	"ServerBrowserEntry"
	{
		"xpos"						"5"
		"ypos"						"0"
		"tall"						"50"
		"wide"						"140"
		"proportionaltoparent"		"0"
		"pin_corner_to_sibling"		"PIN_TOPRIGHT"
		"pin_to_sibling_corner"		"PIN_TOPLEFT"
	}
}
