"resource/ui/mvminworldcurrency.res"
{
	"CurrencyBG"
	{
		"ControlName"		"EditablePanel"
		"fieldName"			"CurrencyBG"
		"xpos"				"0"
		"ypos"				"0"
		"zpos"				"0"
		"wide"				"110"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"bgcolor_override"	"TransparentBlack"
		"PaintBackgroundType"	"2"
	}

	"CurrencyLabel"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"CurrencyLabel"
		"font"				"HudFontSmall"
		"xpos"				"4"
		"ypos"				"0"
		"zpos"				"3"
		"wide"				"50"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"textAlignment"		"west"
		"allcaps"			"0"
		"fgcolor"			"TanLight"
		"labelText"			"#TF_PVE_Missed"
	}

	"CurrencyLabelShadow"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"CurrencyLabelShadow"
		"font"				"HudFontSmall"
		"fgcolor"			"Black"
		"xpos"				"-1"
		"ypos"				"-1"
		"zpos"				"2"
		"wide"				"50"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"textAlignment"		"west"
		"allcaps"			"0"
		"labelText"			"#TF_PVE_Missed"
		"pin_to_sibling"	"CurrencyLabel"
	}

	"CurrencyGood"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"CurrencyGood"
		"font"				"MvMCash"
		"fgcolor"			"CreditsGreen"
		"xpos"				"0"
		"ypos"				"0"
		"zpos"				"4"
		"wide"				"106"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"textAlignment"		"east"
		"labelText"			"%currency%"
	}

	"CurrencyBad"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"CurrencyBad"
		"font"				"MvMCash"
		"fgcolor"			"ColorRed"
		"xpos"				"0"
		"ypos"				"0"
		"zpos"				"4"
		"wide"				"106"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"textAlignment"		"east"
		"labelText"			"%currency%"
	}

	// One shadow for both amounts: the game shows CurrencyGood or CurrencyBad,
	// never both, and they share the same spot and text.
	"CurrencyShadow"
	{
		"ControlName"		"CExLabel"
		"fieldName"			"CurrencyShadow"
		"font"				"MvMCash"
		"fgcolor"			"Black"
		"xpos"				"1"
		"ypos"				"1"
		"zpos"				"2"
		"wide"				"106"
		"tall"				"20"
		"visible"			"1"
		"enabled"			"1"
		"textAlignment"		"east"
		"labelText"			"%currency%"
	}
}