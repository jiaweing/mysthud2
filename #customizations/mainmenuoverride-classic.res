// mysthud option: rayshud's classic main menu.
// Built by tools/customizations.py from rayshud's "Classic Main Menu" variant, as the keys that
// differ from mainmenuoverride-base.res. Do not edit by hand: it is rebuilt on every update.
// To switch it on, move this file into #customizations/_enabled (and back out to switch it off).
"resource/ui/mainmenuoverride.res"
{
	"Background"
	{
		"if_fullmoon"
		{
			"image"		""
		}
	}

	"TFLogoImage"
	{
		"visible"		"1"
	}

	"TFCharacterImage"
	{
		"ypos"		"-80"
	}

	"HudName"
	{
		"wide"			"56"
		"visible"		"0"
		"labelText"		"rayshud"
	}

	"RankModelPanel"
	{
		"ypos"		"cs-0.47"
	}

	"CycleRankTypeButton"
	{
		"xpos"		"250"
		"ypos"		"cs-0.4-05"
	}

	"RankPanel"
	{
		"xpos"		"50"
		"ypos"		"250"
	}

	"NoGCMessage"
	{
		"xpos"		"75"
		"ypos"		"240"
		"wide"		"200"
	}

	"NoGCImage"
	{
		"xpos"		"210"
		"ypos"		"260"
		"image"		"replay\thumbnails\raysfox\shock"
	}

	"TooltipPanel"
	{
		"TipLabel"
		{
			"allcaps"		"1"
		}
	}

	"Notifications_Panel"
	{
		"xpos"		"r250"
	}

	"FriendsContainer"
	{
		"xpos"		"80"
		"ypos"		"310"
		"wide"		"210"

		"SteamFriendsList"
		{
			"wide"		"f20"

			"friendpanel_kv"
			{
				"wide"		"85"
			}
		}
	}

	"CharacterSetupButton"
	{
		"xpos"				"90"
		"ypos"				"85"
		"wide"				"150"
		"labeltext"			"#MMenu_CharacterSetup"
		"textinsetx"		"0"
		"border_armed"		"NoBorder"
	}

	"GeneralStoreButton"
	{
		"wide"				"150"
		"labeltext"			"#StoreTitle"
		"textinsetx"		"0"
		"border_armed"		"NoBorder"
	}

	"SteamWorkshopButton"
	{
		"wide"				"150"
		"AllCaps"			"1"
		"textinsetx"		"0"
		"border_armed"		"NoBorder"
	}

	"SettingButton"
	{
		"wide"				"150"
		"AllCaps"			"1"
		"textinsetx"		"0"
		"border_armed"		"NoBorder"
	}

	"AdvSettingsButton"
	{
		"wide"				"150"
		"textinsetx"		"0"
		"border_armed"		"NoBorder"
	}

	"MinmodeToggle"
	{
		"wide"				"150"
		"AllCaps"			"1"
		"textinsetx"		"0"
		"border_armed"		"NoBorder"
	}

	"AchievementsButton"
	{
		"xpos"		"90"
		"ypos"		"210"
	}

	"CallVoteButton"
	{
		"xpos"						"0"
		"ypos"						"20"
		"pin_to_sibling"			"HomeServerButton"
		"pin_corner_to_sibling"		"PIN_BOTTOMLEFT"
		"pin_to_sibling_corner"		"PIN_BOTTOMLEFT"
	}

	"MutePlayersButton"
	{
		"xpos"						"0"
		"ypos"						"20"
		"pin_corner_to_sibling"		"PIN_BOTTOMLEFT"
		"pin_to_sibling_corner"		"PIN_BOTTOMLEFT"
	}

	"ReportPlayerButton"
	{
		"xpos"						"0"
		"ypos"						"20"
		"pin_corner_to_sibling"		"PIN_BOTTOMLEFT"
		"pin_to_sibling_corner"		"PIN_BOTTOMLEFT"
	}

	"BGPanel1"
	{
		"xpos"					"75"
		"ypos"					"0"
		"wide"					"200"
		"tall"					"f0"
		"bgcolor_override"		"DarkGrey"
	}

	"BGPanel2"
	{
		"visible"		"1"
	}

	"HomeServerButton1"
	{
		"visible"		"0"
		"enabled"		"0"
	}

	"HomeServerButton2"
	{
		"visible"		"0"
		"enabled"		"0"
	}

	"HomeServerButton3"
	{
		"visible"		"0"
		"enabled"		"0"
	}

	"HomeServerButton4"
	{
		"visible"		"0"
		"enabled"		"0"
	}

	"HomeServerButton5"
	{
		"visible"		"0"
		"enabled"		"0"
	}
}
