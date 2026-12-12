using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace TheLastHope.UI
{
    public class MainMenuButtonController : MonoBehaviour
    {

        public void StartGame()
        {
            SceneManager.LoadScene(Scenes.Tutorial);
        }

        public void LoadLevel()
        {
            SceneManager.LoadScene(Scenes.Load);
        }

        public void LoadConfigScreen()
        {
            SceneManager.LoadScene(Scenes.Options);
        }

        public void ExitGameWindow()
        {
            Application.Quit();
        }
    }
}
