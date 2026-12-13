// mysthud option: Shows the 3D player model in rayshud's alternate spot.
// Built by tools/customizations.py from rayshud's "Alternate Player Model" variant, as the keys that
// differ from hudplayerclass-base.res. Do not edit by hand: it is rebuilt on every update.
// To switch it on, move this file into #customizations/_enabled (and back out to switch it off).
"resource/ui/hudplayerclass.res"
{
	"PlayerStatusClassImage"
	{
		"xpos"		"c210"
		"ypos"		"r60"
		"wide"		"60"
		"tall"		"60"
	}

	"PlayerStatusSpyOutlineImage"
	{
		"image"		"replay/thumbnails/transparent"
	}

	"classmodelpanel"
	{
		"xpos"		"0"
		"ypos"		"r200"
		"wide"		"150"
		"tall"		"200"
		"fov"		"23"
		"zpos"		"2"

		"model"
		{
			"angles_x"		"0"
			"angles_y"		"165"
			"origin_x"		"200"
			"origin_y"		"0"
			"origin_z"		"-80"
		}
	}

	"CarryingWeapon"
	{
		"xpos"		"100"
	}
}
