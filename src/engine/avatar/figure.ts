// One entry point for anything an actor can be: a person (build.ts) or a dog (dog.ts). Added 2026-12-04.
import { isDog, type FigureDef } from "../../schema/cast";
import { Avatar } from "./build";
import { Dog } from "./dog";

export type Figure = Avatar | Dog;
export const makeFigure = (def: FigureDef, expression = "neutralTalk"): Figure => (isDog(def) ? new Dog(def, expression) : new Avatar(def, expression));
