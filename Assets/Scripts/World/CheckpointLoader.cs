using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
using TheLastHope.Save;

namespace TheLastHope.World
{
    public class CheckpointLoader : MonoBehaviour
    {

        public void CheckpointLoad()
        {
            PlayerData data = SaveSystem.LoadLastCheckpointData();
            SceneManager.LoadScene(data.lastCheckpoint);
        }

        public void Chapter1Load()
        {
            SaveSystem.ResetCheckpointData();
            SceneManager.LoadScene(Scenes.Tutorial);
        }
        public void Chapter2Load()
        {
            SaveSystem.ResetCheckpointData();
            SceneManager.LoadScene(Scenes.Chapter2Lava);
        }
        public void NewGame()
        {
            SceneManager.LoadScene(Scenes.Tutorial);
            SaveSystem.ResetCheckpointData();
        }
    }
}
