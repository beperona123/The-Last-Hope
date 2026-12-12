namespace TheLastHope
{
    public static class Tags
    {
        public const string Player = "Player";
        public const string ObjMover = "ObjMover";
        public const string Floor = "Floor";
        public const string Lava = "Lava";
        public const string Death = "Death";
        public const string TextItem = "Text Item";
        public const string Music = "Music";
    }

    public static class Scenes
    {
        public const string MainMenu = "MainMenu";
        public const string Load = "Load";
        public const string Options = "Opcoes";
        public const string Settings = "Configurations";
        public const string AboutGame = "Sobreojogo";
        public const string HowToPlay = "Comojogar";
        public const string Credits = "Credits";

        public const string Tutorial = "FaseTutorial";
        public const string Level1Part1 = "Fase1parte1";
        public const string Level1Part2 = "Fase1parte2";
        public const string Level1Part3 = "Fase1parte3";
        public const string Level1Part4 = "Fase1parte4";
        public const string Level1Final = "Fase1final";
        public const string Level1Final1 = "Fase1final1";
        public const string Level1Final2 = "Fase1final2";
        public const string Chapter2Lava = "Chapter 2 - Lava";
        public const string Chapter2PowerPlant = "Chapter 2 - Power Plant";

        public static readonly string[] Chapter1 =
        {
            Tutorial, Level1Part1, Level1Part2, Level1Part3, Level1Part4,
            Level1Final, Level1Final1, Level1Final2,
        };

        public static readonly string[] Chapter2 = { Chapter2Lava, Chapter2PowerPlant };
    }

    public static class PrefsKeys
    {
        public const string Language = "language";
        public const string SoundtrackVolume = "sTVolume";
        public const string EffectsVolume = "fXVolume";
    }

    public static class Languages
    {
        public const string Portuguese = "Portuguese";
        public const string English = "English";
    }
}
