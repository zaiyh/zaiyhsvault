// One entry point for anything an actor can be: a person (build.ts), a dog (dog.ts) or a horse (horse.ts). Added 2026-12-04.
import { isDog, isHorse, type FigureDef } from "../../schema/cast";
import { Avatar } from "./build";
import { Dog } from "./dog";
import { Horse } from "./horse";

export type Figure = Avatar | Dog | Horse;
export const makeFigure = (def: FigureDef, expression = "neutralTalk"): Figure =>
  isDog(def) ? new Dog(def, expression) : isHorse(def) ? new Horse(def, expression) : new Avatar(def, expression);
