using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace TheLastHope.UI
{
public class MainMenuButtonController : MonoBehaviour
{
    private GameObject _startButtonObj;
    private GameObject _continueButtonObj;
    private GameObject _optionsButtonObj;
    private GameObject _loadButtonObj;
    private GameObject _quitButtonObj;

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
