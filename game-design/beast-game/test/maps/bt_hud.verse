# Beast train screens, one set per player: stats panel by the lobby walls, the game bar (clock, hearts, seeds, bottles),
# the noise meter, the beast's eye (what he is doing), jump scare, cutscene bars, toasts and the win / lose screen.
using { /Fortnite.com/UI }
using { /UnrealEngine.com/Temporary/UI }
using { /Verse.org/Colors }
using { /Verse.org/Simulation }

BTMsg<localizes>(S:string):message = "{S}"

# Saved per player between sessions. Fields only ever get added (with defaults) so old saves still load.
bt_profile := class<final><persistable>:
    Unlocked:[]string = array{}
    WinsEasy:int = 0
    WinsMedium:int = 0
    WinsHard:int = 0
    BestStops:int = 0
    TotalStops:int = 0
    Runs:int = 0

var BTProfile<internal>:weak_map(player, bt_profile) = map{}

# Id, name, how to get it. Kid-readable.
bt_achievement := struct<computes>:
    Id:string
    Name:string
    How:string

BTAchievements<internal>:[]bt_achievement = array:
    bt_achievement{Id := "first_stop", Name := "First Stop", How := "Survive your first stop"}
    bt_achievement{Id := "easy_win", Name := "Easy Rider", How := "Win on Easy"}
    bt_achievement{Id := "medium_win", Name := "Night Shift", How := "Win on Medium"}
    bt_achievement{Id := "hard_win", Name := "Last Passenger", How := "Win on Hard"}
    bt_achievement{Id := "untouched", Name := "Untouchable", How := "Win without getting caught"}
    bt_achievement{Id := "close_call", Name := "Close Call", How := "Get caught and still win"}
    bt_achievement{Id := "quiet", Name := "Quiet Feet", How := "Survive a stop without being chased"}
    bt_achievement{Id := "seeds10", Name := "Seed Pocket", How := "Carry 10 seeds in one run"}
    bt_achievement{Id := "bank50", Name := "Seed Hoard", How := "Bank 50 seeds in total"}
    bt_achievement{Id := "stops25", Name := "Train Regular", How := "Survive 25 stops in total"}
    bt_achievement{Id := "revive", Name := "Helping Hand", How := "Free a caught teammate"}
    bt_achievement{Id := "all_modes", Name := "Beast Master", How := "Win Easy, Medium and Hard"}

GetProfile<internal>(P:player)<transacts>:bt_profile =
    if (Pr := BTProfile[P]) then Pr else bt_profile{}

HasAch<internal>(Pr:bt_profile, Id:string)<transacts><decides>:void =
    for (U : Pr.Unlocked, U = Id) {}.Length > 0

# Keep-quiet bar: the last part of the bar is green; click while the fill is in it.
BTQuietGreen<internal>:float = 0.35

bt_hud := class:
    Lobby:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 18.0}
    LobbyBack:color_block = color_block{DefaultColor := NamedColors.Black, DefaultOpacity := 0.65, DefaultDesiredSize := vector2{X := 560.0, Y := 440.0}}
    Plate:texture_block = texture_block{DefaultImage := HudArt.T_Plate, DefaultDesiredSize := vector2{X := 700.0, Y := 110.0}}
    Clock:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 44.0, DefaultJustification := text_justification.Center}
    Bar:text_block = text_block{DefaultTextColor := NamedColors.Gold, DefaultTextSize := 20.0, DefaultJustification := text_justification.Center}
    Heart1:texture_block = texture_block{DefaultImage := HudArt.T_Heart, DefaultDesiredSize := vector2{X := 44.0, Y := 44.0}}
    Heart2:texture_block = texture_block{DefaultImage := HudArt.T_Heart, DefaultDesiredSize := vector2{X := 44.0, Y := 44.0}}
    SeedIcon:texture_block = texture_block{DefaultImage := HudArt.T_Seed, DefaultDesiredSize := vector2{X := 48.0, Y := 48.0}}
    SeedText:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 28.0}
    BottleIcon:texture_block = texture_block{DefaultImage := HudArt.T_Bottle, DefaultDesiredSize := vector2{X := 48.0, Y := 48.0}}
    BottleText:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 28.0}
    EarIcon:texture_block = texture_block{DefaultImage := HudArt.T_Ear, DefaultDesiredSize := vector2{X := 44.0, Y := 44.0}}
    NoiseBack:color_block = color_block{DefaultColor := NamedColors.Black, DefaultOpacity := 0.6, DefaultDesiredSize := vector2{X := 248.0, Y := 22.0}}
    NoiseFill:color_block = color_block{DefaultColor := NamedColors.LimeGreen, DefaultOpacity := 0.95, DefaultDesiredSize := vector2{X := 2.0, Y := 14.0}}
    Eye:texture_block = texture_block{DefaultImage := HudArt.T_EyeAmber, DefaultDesiredSize := vector2{X := 84.0, Y := 84.0}}
    Warn:text_block = text_block{DefaultTextColor := NamedColors.Red, DefaultTextSize := 32.0, DefaultJustification := text_justification.Center}
    Toast:text_block = text_block{DefaultTextColor := NamedColors.Gold, DefaultTextSize := 28.0, DefaultJustification := text_justification.Center}
    BarTop:color_block = color_block{DefaultColor := NamedColors.Black, DefaultOpacity := 1.0}
    BarBottom:color_block = color_block{DefaultColor := NamedColors.Black, DefaultOpacity := 1.0}
    Caption:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 38.0, DefaultJustification := text_justification.Center}
    Shade:color_block = color_block{DefaultColor := NamedColors.Black, DefaultOpacity := 0.8}
    Title:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 72.0, DefaultJustification := text_justification.Center}
    Sub:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 26.0, DefaultJustification := text_justification.Center}
    Scare:texture_block = texture_block{DefaultImage := HudArt.T_Scare_1, DefaultDesiredSize := vector2{X := 1920.0, Y := 1080.0}}
    Hint:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 26.0, DefaultJustification := text_justification.Center}
    QuietText:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 30.0, DefaultJustification := text_justification.Center}
    QuietBack:color_block = color_block{DefaultColor := NamedColors.Black, DefaultOpacity := 0.75, DefaultDesiredSize := vector2{X := 420.0, Y := 34.0}}
    QuietGreen:color_block = color_block{DefaultColor := NamedColors.LimeGreen, DefaultOpacity := 0.45, DefaultDesiredSize := vector2{X := 420.0 * BTQuietGreen, Y := 34.0}}
    QuietFill:color_block = color_block{DefaultColor := NamedColors.Gold, DefaultOpacity := 0.95, DefaultDesiredSize := vector2{X := 2.0, Y := 24.0}}
    # HOW TO PLAY (zaiyh 2026-12-18 asked for an instructions tab): toggled in game, a small key reminder under the counts.
    HelpBack:color_block = color_block{DefaultColor := NamedColors.Black, DefaultOpacity := 0.82, DefaultDesiredSize := vector2{X := 760.0, Y := 470.0}}
    HelpText:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 22.0}
    HelpTag:text_block = text_block{DefaultTextColor := NamedColors.Gold, DefaultTextSize := 18.0, DefaultJustification := text_justification.Center}
    var HelpOn:logic = false
    var ToastId:int = 0
    var EyeNow:int = -1
    # Input-delay pass (2026-12-18): Draw runs 5x a second per player and every widget call is a network message to
    # that player. Remember what was last sent and send only changes; "-" = nothing sent yet. Same screen, far less traffic.
    var EyeText:string = ""
    var SentClock:string = "-"
    var SentCounts:string = "-"
    var SentHint:string = "-"
    var SentQuiet:string = "-"
    var SentNoiseW:float = -1.0
    var SentNoiseCol:int = -1
    var SentQuietW:float = -1.0

    Hearts()<transacts>:[]texture_block = array{Heart1, Heart2}

    # A widget that keeps its own size, pinned to a point of the screen (0..1) plus an offset in pixels.
    Pin(W:widget, AX:float, AY:float, OX:float, OY:float, CX:float, CY:float):canvas_slot = canvas_slot:
        Widget := W
        Anchors := anchors{Minimum := vector2{X := AX, Y := AY}, Maximum := vector2{X := AX, Y := AY}}
        Offsets := margin{Left := OX, Top := OY}
        Alignment := vector2{X := CX, Y := CY}
        SizeToContent := true

    # A widget stretched over a part of the screen.
    Fill(W:widget, Y0:float, Y1:float):canvas_slot = canvas_slot:
        Widget := W
        Anchors := anchors{Minimum := vector2{X := 0.0, Y := Y0}, Maximum := vector2{X := 1.0, Y := Y1}}
        Offsets := margin{}

    GameParts()<transacts>:[]widget = array{Plate, Clock, Bar, SeedIcon, SeedText, BottleIcon, BottleText, EarIcon, NoiseBack, NoiseFill, HelpTag}

    Attach(P:player):void =
        HeartSlots := for (I -> H : Hearts()) do Pin(H, 0.5, 0.0, -330.0 + I * 48.0, 142.0, 0.0, 0.0)
        Root := canvas:
            Slots := array{
                Pin(LobbyBack, 0.0, 0.0, 30.0, 140.0, 0.0, 0.0), Pin(Lobby, 0.0, 0.0, 50.0, 155.0, 0.0, 0.0),
                Pin(Plate, 0.5, 0.0, 0.0, 24.0, 0.5, 0.0), Pin(Clock, 0.5, 0.0, 0.0, 34.0, 0.5, 0.0), Pin(Bar, 0.5, 0.0, 0.0, 92.0, 0.5, 0.0)} + HeartSlots + array{
                Pin(SeedIcon, 0.5, 0.0, -40.0, 140.0, 1.0, 0.0), Pin(SeedText, 0.5, 0.0, -32.0, 146.0, 0.0, 0.0),
                Pin(BottleIcon, 0.5, 0.0, 250.0, 140.0, 1.0, 0.0), Pin(BottleText, 0.5, 0.0, 256.0, 146.0, 0.0, 0.0),
                Pin(EarIcon, 0.5, 1.0, -132.0, -70.0, 1.0, 0.5), Pin(NoiseBack, 0.5, 1.0, -124.0, -70.0, 0.0, 0.5), Pin(NoiseFill, 0.5, 1.0, -120.0, -70.0, 0.0, 0.5),
                Pin(Eye, 0.5, 0.22, 0.0, 0.0, 0.5, 0.0), Pin(Warn, 0.5, 0.22, 0.0, 88.0, 0.5, 0.0), Pin(Toast, 0.5, 0.72, 0.0, 0.0, 0.5, 0.0),
                Fill(BarTop, 0.0, 0.12), Fill(BarBottom, 0.88, 1.0), Pin(Caption, 0.5, 0.94, 0.0, 0.0, 0.5, 0.5),
                Pin(Hint, 0.5, 0.80, 0.0, 0.0, 0.5, 0.5), Pin(HelpTag, 0.5, 0.0, 0.0, 196.0, 0.5, 0.0),
                Pin(HelpBack, 0.5, 0.5, 0.0, 0.0, 0.5, 0.5), Pin(HelpText, 0.5, 0.5, -350.0, -215.0, 0.0, 0.0),
                Pin(QuietText, 0.5, 0.6, 0.0, -48.0, 0.5, 0.5), Pin(QuietBack, 0.5, 0.6, -210.0, 0.0, 0.0, 0.5), Pin(QuietGreen, 0.5, 0.6, 210.0, 0.0, 1.0, 0.5), Pin(QuietFill, 0.5, 0.6, -205.0, 0.0, 0.0, 0.5),
                Fill(Shade, 0.0, 1.0), Pin(Title, 0.5, 0.3, 0.0, 0.0, 0.5, 0.5), Pin(Sub, 0.5, 0.42, 0.0, 0.0, 0.5, 0.0), Fill(Scare, 0.0, 1.0)}
        if (UI := GetPlayerUI[P]):
            UI.AddWidget(Root, player_ui_slot{ZOrder := 5})
        for (W : array{Shade, Title, Sub, Warn, Toast, Lobby, LobbyBack, Eye, BarTop, BarBottom, Caption, Scare, Hint, QuietText, QuietBack, QuietGreen, QuietFill, HelpBack, HelpText}):
            Show(W, false)
        ShowGame(false)

    ToggleHelp(Text:string):void =
        set HelpOn = if (HelpOn?) then false else true
        HelpText.SetText(BTMsg(Text))
        Show(HelpBack, HelpOn)
        Show(HelpText, HelpOn)

    SetHelpTag(Text:string):void =
        HelpTag.SetText(BTMsg(Text))

    Show(W:widget, On:logic):void =
        W.SetVisibility(if (On?) then widget_visibility.Visible else widget_visibility.Collapsed)

    # The whole in-game bar on or off.
    ShowGame(On:logic):void =
        for (W : GameParts()):
            Show(W, On)
        for (H : Hearts()):
            Show(H, On)
        set SentCounts = "-"                                 # the hearts' visibility was just overwritten
        if (not On?):
            SetEye(0, "")

    ShowLobby(Text:string):void =
        Lobby.SetText(BTMsg(Text))
        Show(Lobby, true)
        Show(LobbyBack, true)

    HideLobby():void =
        Show(Lobby, false)
        Show(LobbyBack, false)

    # Just the plate with one line, for the countdown in the station. Empty text hides it.
    SetCountdown(Text:string):void =
        On := if (Text.Length > 0) then true else false
        set SentClock = "-"
        Clock.SetText(BTMsg(Text))
        Bar.SetText(BTMsg(""))
        Clock.SetTextColor(NamedColors.White)
        for (W : array{Plate, Clock, Bar}):
            Show(W, On)

    SetClock(Text:string, Urgent:logic, Line:string):void =
        U := if (Urgent?) then "1" else "0"
        Key := "{Text}|{U}|{Line}"
        if (Key <> SentClock):
            set SentClock = Key
            Clock.SetText(BTMsg(Text))
            Clock.SetTextColor(if (Urgent?) then NamedColors.Red else NamedColors.White)
            Bar.SetText(BTMsg(Line))

    SetCounts(Lives:int, MaxLives:int, Seeds:string, Bottles:int, ThrowKey:string):void =
        Key := "{Lives}|{MaxLives}|{Seeds}|{Bottles}|{ThrowKey}"
        if (Key <> SentCounts):
            set SentCounts = Key
            for (I -> H : Hearts()):
                H.SetImage(if (I < Lives) then HudArt.T_Heart else HudArt.T_HeartOff)
                Show(H, if (I < MaxLives) then true else false)
            SeedText.SetText(BTMsg(Seeds))
            BottleText.SetText(BTMsg(if (Bottles > 0) then "x{Bottles}   [{ThrowKey}] THROW" else "x0"))

    # Amount 0..1; loud = the beast can hear it.
    SetNoise(Amount:float, Loud:logic):void =
        W := 2.0 + 238.0 * Clamp(Amount, 0.0, 1.0)
        if (BarMoved[W, SentNoiseW, 240.0]):                       # under half a pixel of change is invisible
            set SentNoiseW = W
            NoiseFill.SetDesiredSize(vector2{X := W, Y := 14.0})
        Col := if (Loud?) then 2 else if (Amount > 0.5) then 1 else 0
        if (Col <> SentNoiseCol):
            set SentNoiseCol = Col
            NoiseFill.SetColor(if (Col = 2) then NamedColors.Red else if (Col = 1) then NamedColors.Gold else NamedColors.LimeGreen)

    # 0 = he has no idea, 1 = he heard something or is searching, 2 = he is after you.
    SetEye(Level:int, Text:string):void =
        if (Level <> EyeNow or (Level > 0 and Text <> EyeText)):
            set EyeNow = Level
            set EyeText = Text
            Eye.SetImage(if (Level = 2) then HudArt.T_EyeRed else HudArt.T_EyeAmber)
            Warn.SetTextColor(if (Level = 2) then NamedColors.Red else NamedColors.Gold)
            Warn.SetText(BTMsg(Text))
            Show(Eye, if (Level > 0) then true else false)
            Show(Warn, if (Level > 0) then true else false)

    # A line near the bottom: "E: HIDE". Empty hides it.
    SetHint(Text:string):void =
        if (Text <> SentHint):
            set SentHint = Text
            Hint.SetText(BTMsg(Text))
            Show(Hint, if (Text.Length > 0) then true else false)

    # The keep-quiet bar. Amount 0..1 of the time gone; InGreen = click now.
    SetQuiet(On:logic, Amount:float, InGreen:logic):void =
        O := if (On?) then "1" else "0"
        G := if (InGreen?) then "1" else "0"
        Changed := if ("{O}{G}" <> SentQuiet) then true else false
        if (Changed?):
            set SentQuiet = "{O}{G}"
            for (W : array{QuietText, QuietBack, QuietGreen, QuietFill}):
                Show(W, On)
            QuietFill.SetColor(if (InGreen?) then NamedColors.LimeGreen else NamedColors.Gold)
            QuietText.SetText(BTMsg(if (InGreen?) then "CLICK NOW!" else "HOLD YOUR BREATH...  click in the green"))
        Px := 2.0 + 408.0 * Clamp(Amount, 0.0, 1.0)
        if (Changed? or BarMoved[Px, SentQuietW, 410.0]):
            set SentQuietW = Px
            QuietFill.SetDesiredSize(vector2{X := Px, Y := 24.0})

    # A bar fill needs resending: it moved half a pixel or more, or it just reached an end (so it rests exactly there).
    BarMoved(W:float, Sent:float, Full:float)<transacts><decides>:void =
        W <> Sent
        Abs(W - Sent) >= 0.5 or W <= 2.0 or W >= Full

    ShowToast(Text:string)<suspends>:void =
        set ToastId += 1
        Mine := ToastId
        Toast.SetText(BTMsg(Text))
        Show(Toast, true)
        Sleep(4.0)
        if (ToastId = Mine):
            Show(Toast, false)

    # Film bars and a caption while the train rides.
    Cinema(On:logic, Text:string):void =
        Caption.SetText(BTMsg(Text))
        for (W : array{BarTop, BarBottom, Caption}):
            Show(W, On)

    # The beast's face lunges at the screen, about 1.2 s.
    JumpScare()<suspends>:void =
        Scare.SetImage(HudArt.T_Scare_1)
        Show(Scare, true)
        Sleep(0.1)
        Scare.SetImage(HudArt.T_Scare_2)
        Sleep(0.08)
        for (I := 0..5):
            Scare.SetImage(HudArt.T_Scare_3)
            Sleep(0.07)
            Scare.SetImage(HudArt.T_Scare_4)
            Sleep(0.09)
        Show(Scare, false)

    ShowResult(Won:logic, Details:string):void =
        ShowGame(false)
        Title.SetTextColor(if (Won?) then NamedColors.LimeGreen else NamedColors.Red)
        Title.SetText(BTMsg(if (Won?) then "YOU ESCAPED!" else "THE BEAST GOT YOU"))
        Sub.SetText(BTMsg(Details))
        for (W : array{Shade, Title, Sub}):
            Show(W, true)

    HideResult():void =
        for (W : array{Shade, Title, Sub}):
            Show(W, false)
