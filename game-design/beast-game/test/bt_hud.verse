# Beast train screens, one set per player: lobby board (mode, stats, achievements), the run bar (stop, lives,
# seeds), the "beast hears you" warning, achievement toasts and the win / lose screen.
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
    bt_achievement{Id := "quiet", Name := "Quiet Feet", How := "Survive a stop without the beast hurrying"}
    bt_achievement{Id := "seeds10", Name := "Seed Pocket", How := "Carry 10 seeds in one run"}
    bt_achievement{Id := "bank50", Name := "Seed Hoard", How := "Bank 50 seeds in total"}
    bt_achievement{Id := "stops25", Name := "Train Regular", How := "Survive 25 stops in total"}
    bt_achievement{Id := "revive", Name := "Helping Hand", How := "Free a caught teammate"}
    bt_achievement{Id := "all_modes", Name := "Beast Master", How := "Win Easy, Medium and Hard"}

GetProfile<internal>(P:player)<transacts>:bt_profile =
    if (Pr := BTProfile[P]) then Pr else bt_profile{}

HasAch<internal>(Pr:bt_profile, Id:string)<transacts><decides>:void =
    for (U : Pr.Unlocked, U = Id) {}.Length > 0

bt_hud := class:
    Lobby:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 18.0}
    LobbyBack:color_block = color_block{DefaultColor := NamedColors.Black, DefaultOpacity := 0.65, DefaultDesiredSize := vector2{X := 560.0, Y := 480.0}}
    Bar:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 26.0, DefaultJustification := text_justification.Center}
    Warn:text_block = text_block{DefaultTextColor := NamedColors.Red, DefaultTextSize := 34.0, DefaultJustification := text_justification.Center}
    Toast:text_block = text_block{DefaultTextColor := NamedColors.Gold, DefaultTextSize := 28.0, DefaultJustification := text_justification.Center}
    Shade:color_block = color_block{DefaultColor := NamedColors.Black, DefaultOpacity := 0.8}
    Title:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 72.0, DefaultJustification := text_justification.Center}
    Sub:text_block = text_block{DefaultTextColor := NamedColors.White, DefaultTextSize := 26.0, DefaultJustification := text_justification.Center}
    var ToastId:int = 0
    var Warning:logic = false

    Attach(P:player):void =
        Root := canvas:
            Slots := array:
                canvas_slot:
                    Widget := Shade
                    Anchors := anchors{Minimum := vector2{X := 0.0, Y := 0.0}, Maximum := vector2{X := 1.0, Y := 1.0}}
                    Offsets := margin{}
                canvas_slot:
                    Widget := LobbyBack
                    Anchors := anchors{Minimum := vector2{X := 0.0, Y := 0.0}, Maximum := vector2{X := 0.0, Y := 0.0}}
                    Offsets := margin{Left := 30.0, Top := 140.0}
                    SizeToContent := true
                canvas_slot:
                    Widget := Lobby
                    Anchors := anchors{Minimum := vector2{X := 0.0, Y := 0.0}, Maximum := vector2{X := 0.0, Y := 0.0}}
                    Offsets := margin{Left := 50.0, Top := 155.0}
                    SizeToContent := true
                canvas_slot:
                    Widget := Bar
                    Anchors := anchors{Minimum := vector2{X := 0.5, Y := 0.06}, Maximum := vector2{X := 0.5, Y := 0.06}}
                    Alignment := vector2{X := 0.5, Y := 0.0}
                    SizeToContent := true
                canvas_slot:
                    Widget := Warn
                    Anchors := anchors{Minimum := vector2{X := 0.5, Y := 0.2}, Maximum := vector2{X := 0.5, Y := 0.2}}
                    Alignment := vector2{X := 0.5, Y := 0.0}
                    SizeToContent := true
                canvas_slot:
                    Widget := Toast
                    Anchors := anchors{Minimum := vector2{X := 0.5, Y := 0.72}, Maximum := vector2{X := 0.5, Y := 0.72}}
                    Alignment := vector2{X := 0.5, Y := 0.0}
                    SizeToContent := true
                canvas_slot:
                    Widget := Title
                    Anchors := anchors{Minimum := vector2{X := 0.5, Y := 0.3}, Maximum := vector2{X := 0.5, Y := 0.3}}
                    Alignment := vector2{X := 0.5, Y := 0.5}
                    SizeToContent := true
                canvas_slot:
                    Widget := Sub
                    Anchors := anchors{Minimum := vector2{X := 0.5, Y := 0.42}, Maximum := vector2{X := 0.5, Y := 0.42}}
                    Alignment := vector2{X := 0.5, Y := 0.0}
                    SizeToContent := true
        if (UI := GetPlayerUI[P]):
            UI.AddWidget(Root, player_ui_slot{ZOrder := 5})
        for (W : array{Shade, Title, Sub, Bar, Warn, Toast}):
            W.SetVisibility(widget_visibility.Collapsed)

    Show(W:widget, On:logic):void =
        W.SetVisibility(if (On?) then widget_visibility.Visible else widget_visibility.Collapsed)

    ShowLobby(Text:string):void =
        Lobby.SetText(BTMsg(Text))
        Show(Lobby, true)
        Show(LobbyBack, true)
        Show(Bar, false)
        Show(Warn, false)

    HideLobby():void =
        Show(Lobby, false)
        Show(LobbyBack, false)

    SetBar(Text:string):void =
        Bar.SetText(BTMsg(Text))
        Show(Bar, true)

    SetWarning(On:logic):void =
        if (On <> Warning):
            set Warning = On
            Warn.SetText(BTMsg("THE BEAST HEARS YOU!  Slow down"))
            Show(Warn, On)

    ShowToast(Text:string)<suspends>:void =
        set ToastId += 1
        Mine := ToastId
        Toast.SetText(BTMsg(Text))
        Show(Toast, true)
        Sleep(4.0)
        if (ToastId = Mine):
            Show(Toast, false)

    ShowResult(Won:logic, Details:string):void =
        Title.SetTextColor(if (Won?) then NamedColors.LimeGreen else NamedColors.Red)
        Title.SetText(BTMsg(if (Won?) then "YOU ESCAPED!" else "THE BEAST GOT YOU"))
        Sub.SetText(BTMsg(Details))
        set Warning = false
        for (W : array{Shade, Title, Sub}):
            Show(W, true)
        Show(Warn, false)
        Show(Bar, false)

    HideResult():void =
        for (W : array{Shade, Title, Sub}):
            Show(W, false)
