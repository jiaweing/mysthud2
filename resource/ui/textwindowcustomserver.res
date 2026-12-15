#base "textwindow.res"

// The big window a server asks for with "customsvr 1". The page is the size of TF2's own
// (640 x 430), so a site drawn for the stock window fits. It is as wide as a 4:3 screen.
"resource/ui/textwindowcustomserver.res"
{
	"MainBG"
	{
		"xpos"				"c-326"
		"ypos"				"2"
		"wide"				"652"
		"tall"				"476"
	}

	"TFMessageTitle"
	{
		"xpos"				"c-320"
		"ypos"				"8"
		"wide"				"640"
	}

	"TFTextMessage"
	{
		"font"				"Cerbetica16"
		"xpos"				"c-310"
		"ypos"				"40"
		"wide"				"620"
		"tall"				"398"
	}

	"HTMLMessage"
	{
		"xpos"				"c-320"
		"ypos"				"8"
		"wide"				"640"
		"tall"				"430"
	}

	"ok"
	{
		"xpos"				"c-326"
		"ypos"				"443"
		"wide"				"652"
	}
}
