# Grey-block proof test for the beast train (test 2 and 3). Throwaway code.
# Set as the NPC Behavior on the beast's NPC Character Definition.
# It only chases: catching, timing and the BT|BEAST log lines live in train_test_device.
using { /Fortnite.com/AI }
using { /Fortnite.com/Characters }
using { /Fortnite.com/Playspaces }
using { /Verse.org/Simulation }
using { /Verse.org/SceneGraph }
using { /Verse.org/SpatialMath }

beast_behavior := class(npc_behavior):

    # Players farther than this (cm) are ignored, e.g. anyone back on the train.
    ChaseRange:float = 6000.0

    OnBegin<override>()<suspends>:void =
        if (Me := GetEntity[], Actions := Me.GetComponent[npc_actions_component], Space := Me.GetPlayspaceForEntity[]):
            Print("BT|BEHAVIOR start")
            Sleep(2.0)
            Here := Me.GetGlobalTransform().Translation
            Print("BT|PROBE pos={Here.Forward},{Here.Left},{Here.Up}")
            Near := vector3{Forward := Here.Forward + 300.0, Left := Here.Left, Up := Here.Up}
            R1 := Actions.NavigateTo(MakeNavigationTarget(Near), ?ReachRadius := 50.0)
            if (E1 := R1.GetError[]) then Print("BT|PROBE point_nav=error_{ErrorName(E1)}") else Print("BT|PROBE point_nav=ok")
            if (Agent := GetAgent[], Nav := Agent.GetFortCharacter[].GetNavigatable[]):
                R2 := Nav.NavigateTo(MakeNavigationTarget(Here))
                Print("BT|PROBE old_nav={NavName(R2)}")
            else:
                Print("BT|PROBE old_nav=no_navigatable")
            var LastError:string = ""
            var Calls:int = 0
            var Fails:int = 0
            loop:
                MyPos := Me.GetGlobalTransform().Translation
                var Best:?agent = false
                var BestD:float = ChaseRange
                for (P : Space.GetPlayers(), Body := P.GetFortCharacter[].GetEntity[]):
                    D := Distance(MyPos, Body.GetGlobalTransform().Translation)
                    if (D < BestD):
                        set BestD = D
                        set Best = option{P}
                if (Target := Best?):
                    # Re-aim every second so the beast follows a running player.
                    race:
                        block:
                            Result := Actions.NavigateTo(MakeNavigationTarget(Target), ?MovementType := movement_type.Running, ?ReachRadius := 50.0)
                            set Calls += 1
                            if (NavErr := Result.GetError[]):
                                Name := ErrorName(NavErr)
                                set Fails += 1
                                if (Name <> LastError or Mod[Fails, 10] = 0):
                                    Print("BT|BEHAVIOR nav_error={Name} fails={Fails} of={Calls} dist_cm={BestD}")
                                    set LastError = Name
                            else:
                                Print("BT|BEHAVIOR nav_ok calls={Calls} dist_cm={BestD}")
                            Sleep(1.0) # a finished or failed path must not spin the loop
                        Sleep(1.0)
                else:
                    Actions.Idle(?Duration := 1.0)
        else:
            Print("BT|BEHAVIOR FAIL no entity, npc_actions_component or playspace")

    NavName(R:navigation_result):string =
        case (R):
            navigation_result.Reached => "reached"
            navigation_result.PartiallyReached => "partial"
            navigation_result.Interrupted => "interrupted"
            navigation_result.Blocked => "blocked"
            navigation_result.Unreachable => "unreachable"

    ErrorName(E:navigation_action_error_type):string =
        case (E):
            navigation_action_error_type.Invalid => "invalid"
            navigation_action_error_type.Interrupted => "interrupted"
            navigation_action_error_type.Blocked => "blocked"
            navigation_action_error_type.Unreachable => "unreachable"
            _ => "other"
