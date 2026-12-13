// mysthud option: Adds a team coloured cross next to the health number. Do not combine with hudplayerhealth-broesel.
// Built by tools/customizations.py from rayshud's "Team Cross" variant, as the keys that
// differ from hudplayerhealth-base.res. Do not edit by hand: it is rebuilt on every update.
// To switch it on, move this file into #customizations/_enabled (and back out to switch it off).
"resource/ui/hudplayerhealth.res"
{
	"PlayerStatusHealthImage"
	{
		"visible"		"1"
	}

	"PlayerStatusHealthImageBG"
	{
		"wide"				"40"
		"wide_minmode"		"22"
	}

	"PlayerStatusHealthBonusImage"
	{
		"xpos"				"52"
		"ypos"				"33"
		"xpos_minmode"		"91"
		"ypos_minmode"		"39"
		"wide"				"40"
		"tall"				"40"
		"wide_minmode"		"25"
		"tall_minmode"		"25"
	}

	"PlayerHealthValue"
	{
		"font"				"Cerbetica56"
		"xpos_minmode"		"0"
		"ypos_minmode"		"0"
	}

	"PlayerHealthShadow"
	{
		"font"				"Cerbetica56"
		"xpos_minmode"		"-2"
		"ypos_minmode"		"-2"
	}

	"HPBorderPanel1"
	{
		"visible"		"1"
	}

	"HPBorderPanel2"
	{
		"visible"		"1"
	}
}
