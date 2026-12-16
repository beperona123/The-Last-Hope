using UnityEngine;
using UnityEngine.UI;
using TheLastHope.Save;

namespace TheLastHope.UI
{
    [RequireComponent(typeof(Button))]
    public class DisableContinueButton : MonoBehaviour
    {
        // Checa só no OnEnable porque o save muda apenas ao carregar cena
        private void OnEnable()
        {
            GetComponent<Button>().interactable = !SaveSystem.CheckContinueDisabled();
        }
    }
}
