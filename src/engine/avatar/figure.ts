// One entry point for anything an actor can be: a person (build.ts), a dog (dog.ts), a horse (horse.ts) or a pig (pig.ts, 2026-12-05). Added 2026-12-04.
import { isDog, isHorse, isPig, isRooster, type FigureDef } from "../../schema/cast";
import { Avatar } from "./build";
import { Dog } from "./dog";
import { Horse } from "./horse";
import { Pig } from "./pig";
import { Rooster } from "./rooster";

export type Figure = Avatar | Dog | Horse | Pig | Rooster;
export const makeFigure = (def: FigureDef, expression = "neutralTalk"): Figure =>
  isDog(def) ? new Dog(def, expression) : isHorse(def) ? new Horse(def, expression) : isPig(def) ? new Pig(def, expression) : isRooster(def) ? new Rooster(def, expression) : new Avatar(def, expression);
