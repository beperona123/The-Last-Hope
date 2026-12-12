using UnityEngine;
using System.IO;
using TheLastHope.Player;

namespace TheLastHope.Save
{
    public static class SaveSystem
    {
        private static string SavePath
        {
            get { return Path.Combine(Application.persistentDataPath, "playerCheckpoints.save"); }
        }

        public static void SaveLastCheckpointData(CharacterControl characterControl)
        {
            PlayerData data = new PlayerData(characterControl);
            File.WriteAllText(SavePath, JsonUtility.ToJson(data));
        }

        public static PlayerData LoadLastCheckpointData()
        {
            PlayerData data = ReadSave();
            if (data == null)
            {
                Debug.LogError("Save file not found or invalid in " + SavePath);
            }
            return data;
        }

        public static void ResetCheckpointData()
        {
            if (File.Exists(SavePath))
            {
                File.WriteAllText(SavePath, string.Empty);
            }
        }

        // True when there is no valid save, so the Continue button must be disabled.
        public static bool CheckContinueDisabled()
        {
            return ReadSave() == null;
        }

        // Returns the saved data, or null when there is none.
        public static PlayerData CheckChaptersDisabled()
        {
            return ReadSave();
        }

        private static PlayerData ReadSave()
        {
            if (!File.Exists(SavePath))
            {
                return null;
            }
            string json = File.ReadAllText(SavePath);
            if (string.IsNullOrEmpty(json))
            {
                return null;
            }
            try
            {
                PlayerData data = JsonUtility.FromJson<PlayerData>(json);
                return string.IsNullOrEmpty(data?.lastCheckpoint) ? null : data;
            }
            catch (System.ArgumentException)
            {
                // Old BinaryFormatter saves are not valid JSON; treat them as "no save".
                return null;
            }
        }
    }
}
