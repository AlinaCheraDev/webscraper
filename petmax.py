import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
import traceback

SAMPLE_HTML = """
<html lang="ro-ro" class="menu-wrapper"><head>
		<meta charset="UTF-8">

		<script src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-main.js" charset="UTF-8" crossorigin="*"></script><script src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-vendor.js" charset="UTF-8" crossorigin="*"></script><script src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-vendors.js" charset="UTF-8" crossorigin="*"></script><script src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-common.js" charset="UTF-8" crossorigin="*"></script><script src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-runtime.js" charset="UTF-8" crossorigin="*"></script><script src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-app.js" charset="UTF-8" crossorigin="*"></script><script async="" src="//www.gstatic.com/call-tracking/call-tracking_9.js" nonce="null"></script><script type="text/javascript" async="" src="https://www.gstatic.com/wcm/loader.js"></script><script type="text/javascript" async="" src="https://www.googletagmanager.com/gtag/js?id=G-2PE84NFTCZ&amp;cx=c&amp;gtm=4e5a11"></script><script type="text/javascript" async="" src="https://www.googletagmanager.com/gtag/js?id=AW-958567736&amp;cx=c&amp;gtm=4e5a11"></script><script async="" id="nzm-tracker" data-site-id="92018-5283-000000000000000000000000-2b42ec84bdc085317fb6cd9e9e578ca9" src="https://retargeting.newsmanapp.com/js/retargeting/track.js"></script><script async="" src="https://embed.tawk.to/5ded169543be710e1d211c9a/default" charset="UTF-8" crossorigin="*"></script><script src="https://connect.facebook.net/signals/config/299141791235044?v=2.9.233&amp;r=stable&amp;domain=www.petmax.ro&amp;hme=dcbbef44c997927c5af260dbc0059090127dce285cd316734e66d01ffe06084e&amp;ex_m=88%2C150%2C130%2C19%2C123%2C62%2C42%2C124%2C69%2C61%2C137%2C77%2C13%2C87%2C27%2C118%2C109%2C67%2C70%2C117%2C134%2C96%2C139%2C7%2C3%2C4%2C6%2C5%2C2%2C78%2C86%2C140%2C214%2C162%2C56%2C219%2C216%2C217%2C49%2C177%2C26%2C66%2C223%2C222%2C165%2C29%2C55%2C8%2C58%2C82%2C83%2C84%2C89%2C113%2C28%2C25%2C116%2C112%2C111%2C131%2C68%2C133%2C132%2C44%2C114%2C54%2C106%2C12%2C136%2C39%2C205%2C207%2C172%2C22%2C23%2C24%2C16%2C17%2C38%2C34%2C36%2C35%2C73%2C79%2C81%2C94%2C122%2C125%2C40%2C95%2C20%2C18%2C100%2C63%2C32%2C127%2C126%2C128%2C119%2C21%2C31%2C53%2C93%2C135%2C64%2C15%2C30%2C187%2C158%2C265%2C203%2C148%2C190%2C183%2C91%2C115%2C72%2C104%2C48%2C41%2C102%2C103%2C108%2C52%2C14%2C110%2C101%2C59%2C43%2C97%2C47%2C50%2C46%2C85%2C138%2C0%2C107%2C11%2C105%2C9%2C1%2C51%2C80%2C57%2C129%2C60%2C99%2C76%2C75%2C45%2C120%2C74%2C71%2C65%2C98%2C90%2C37%2C121%2C33%2C92%2C10%2C141" async=""></script><script src="https://connect.facebook.net/ro_RO/sdk.js?hash=dbc77d469b989c95fe02c272680e5fc8" async="" crossorigin="anonymous"></script><script id="facebook-jssdk" src="https://connect.facebook.net/ro_RO/sdk/xfbml.customerchat.js"></script><script async="" src="//connect.facebook.net/en_US/fbevents.js"></script><script async="" src="https://www.googletagmanager.com/gtm.js?id=GTM-N4XP38F"></script><script src="https://gomagcdn.ro/themes/fashion/js/lazysizes.min.js?v=92751324-4.213" async=""></script>

		<script>
			function g_js(callbk){typeof callbk === 'function' ? window.addEventListener("DOMContentLoaded", callbk, false) : false;}
		</script>

					<link rel="stylesheet" href="https://gomagcdn.ro/themes/_fonts/Open-Sans.css" type="text/css"><link rel="icon" sizes="48x48" href="https://gomagcdn.ro/domains/petmax.ro/files/favicon/favicon.png">
			<link rel="apple-touch-icon" sizes="57x57" href="https://gomagcdn.ro/domains/petmax.ro/files/favicon/favicon.png">
		
		<style>
			/*body.loading{overflow:hidden;}
			body.loading #wrapper{opacity: 0;visibility: hidden;}
			body #wrapper{opacity: 1;visibility: visible;transition:all .1s ease-out;}*/

			.main-header .main-menu{min-height:43px;}
			.-g-hide{visibility:hidden;opacity:0;}

					</style>
							<link rel="preload" as="image" href="https://gomagcdn.ro/domains/petmax.ro/files/product/large/servetele-umede-absorbant-plus-antibacterian-pet-wipes-aloe-vera-80-bucati-copie-1787-8871.jpg">
					<link rel="preload" as="image" href="https://gomagcdn.ro/domains/petmax.ro/files/product/large/Royal-Canine-Feline-Sterilised-37,-2-kg.jpg-252-2856.jpg">
				<link rel="preconnect" href="https://gomagcdn.ro"><link rel="dns-prefetch" href="https://fonts.googleapis.com"><link rel="dns-prefetch" href="https://fonts.gstatic.com"><link rel="dns-prefetch" href="https://connect.facebook.net"><link rel="dns-prefetch" href="https://www.facebook.com"><link rel="dns-prefetch" href="https://event.2performant.com"><link rel="dns-prefetch" href="https://www.googletagmanager.com"><link rel="dns-prefetch" href="https://static.hotjar.com"><link rel="dns-prefetch" href="https://googleads.g.doubleclick.net"><link rel="dns-prefetch" href="https://retargeting.newsmanapp.com"><link rel="dns-prefetch" href="https://embed.tawk.to">
					<link rel="stylesheet" href="https://gomagcdn.ro/themes/fashion/css/main-min.css?v=92751324-4.213-1" data-values="{&quot;blockScripts&quot;: &quot;1&quot;}">
		
					<link rel="stylesheet" href="https://www.petmax.ro/theme/default.css?v=31665000518">
		
						<link rel="stylesheet" href="https://gomagcdn.ro/themes/fashion/css/dev-style.css?v=92751324-4.213-1">
		
		
		
		<link rel="preload" href="https://gomagcdn.ro/themes/fashion/js/plugins.js?v=92751324-4.213" as="script">

		
					<link rel="preload" href="https://www.petmax.ro/theme/default.js?v=31665000518" as="script">
		
		<link rel="alternate" hreflang="x-default" href="https://www.petmax.ro/hrana-uscata-pisici">
		<link rel="preload" href="https://gomagcdn.ro/themes/fashion/js/dev.js?v=92751324-4.213" as="script">

									<link rel="next" href="https://www.petmax.ro/hrana-uscata-pisici?p=1"><script>
 window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}

  var cookieValue = '';
  var name = 'g_c_consent' + "=";
  var decodedCookie = decodeURIComponent(document.cookie);
  var ca = decodedCookie.split(';');
  for(var i = 0; i <ca.length; i++) {
	var c = ca[i];
	while (c.charAt(0) == ' ') {
	  c = c.substring(1);
	}
	if (c.indexOf(name) == 0) {
	  cookieValue = c.substring(name.length, c.length);
	}
  }



if(cookieValue == ''){
	gtag('consent', 'default', {
	  'ad_storage': 'granted',
	  'ad_user_data': 'granted',
	  'ad_personalization': 'granted',
	  'analytics_storage': 'granted',
	  'personalization_storage': 'granted',
	  'functionality_storage': 'granted',
	  'security_storage': 'granted'
	});
	} else if(cookieValue != '-1'){


			gtag('consent', 'default', {
			'ad_storage': 'granted',
			'ad_user_data': 'granted',
			'ad_personalization': 'granted',
			'analytics_storage': 'granted',
			'personalization_storage': 'granted',
			'functionality_storage': 'granted',
			'security_storage': 'granted'
		});
	} else {
	 gtag('consent', 'default', {
		  'ad_storage': 'denied',
		  'ad_user_data': 'denied',
		  'ad_personalization': 'denied',
		  'analytics_storage': 'denied',
			'personalization_storage': 'denied',
			'functionality_storage': 'denied',
			'security_storage': 'denied'
		});

		 }
</script>
<!-- Global site tag (gtag.js) - Google Ads: 958567736 -->
<script async="" src="https://www.googletagmanager.com/gtag/js?id=AW-958567736"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  gtag('config', 'AW-958567736');
</script>

<script>
  gtag('config', 'AW-958567736/78sNCPOwkeEBELiqiskD', {
    'phone_conversion_number': '0770746657'
  });
</script><!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-N4XP38F');</script>
<!-- End Google Tag Manager -->					
		<meta name="expires" content="never">
		<meta name="revisit-after" content="1 days">
					<meta name="author" content="Gomag">
				<title>Hrana uscata pentru pisici - PetMax.ro</title>


					<meta name="robots" content="index,follow">
						
		<meta name="description" content="Cumpara acum mancare uscata pentru pisici! Profita de ofertele la hrana deshidratata in petshop-ul nostru online, chiar astazi:">
		<meta class="viewport" name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
							<meta property="og:description" content="Cumpara acum mancare uscata pentru pisici! Profita de ofertele la hrana deshidratata in petshop-ul nostru online, chiar astazi:">
							<meta property="og:image" content="https://www.petmax.rohttps://gomagcdn.ro/domains/petmax.ro/files/company/logo6793.jpg">
															<link rel="canonical" href="https://www.petmax.ro/hrana-uscata-pisici">
			<meta property="og:url" content="https://www.petmax.ro/hrana-uscata-pisici">
						
		<meta name="distribution" content="Global">
		<meta name="owner" content="www.petmax.ro">
		<meta name="publisher" content="www.petmax.ro">
		<meta name="rating" content="General">
		<meta name="copyright" content="Copyright www.petmax.ro 2025. All rights reserved">
		<link rel="search" href="https://www.petmax.ro/opensearch.ro.xml" type="application/opensearchdescription+xml" title="Cautare">

		
							<script src="https://gomagcdn.ro/themes/fashion/js/jquery-2.1.4.min.js"></script>
			<script defer="" src="https://gomagcdn.ro/themes/fashion/js/jquery.autocomplete.js?v=20181023"></script>
			<script src="https://gomagcdn.ro/themes/fashion/js/gomag.config.js?v=92751324-4.213"></script>
			<script src="https://gomagcdn.ro/themes/fashion/js/gomag.js?v=92751324-4.213"></script>
		
													<script>
$.Gomag.bind('User/Data/AffiliateMarketing/HideTrafiLeak', function(event, data){

    //hide tawk.to widget
	Tawk_API = Tawk_API || {};
	Tawk_API.onBeforeLoad = function(){
		Tawk_API.hideWidget();
	};
});
</script>
<script>
	var items = [];
	
			items.push(
			{
				id		:'VET-92',
				name	:'Servetele umede Antibacterial Pet WET Wipes, BABY POWDER- pachet 80 buc',
				brand	:'VET EXPERT',
				category:'Hrana Uscata Pisici',
				price	:18.3755,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-213',
				name	:'Royal Canin Feline Sterilised 37, 2 kg',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:84.5997,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-223',
				name	:'Royal Canin Kitten, 400 g',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:28.3185,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'PUR-14',
				name	:'Cat Chow Adult Ton si Somon 15 kg',
				brand	:'PURINA',
				category:'Hrana Uscata Pisici',
				price	:202.6500,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'VET-47',
				name	:'4T Veterinary Diet Intestinal Cat VetExpert, 2 kg',
				brand	:'VET EXPERT',
				category:'Hrana Uscata Pisici',
				price	:77.6425,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'BRI-77',
				name	:'Brit Care Cat Fillets in Gravy Choise Chicken 85 g',
				brand	:'Brit',
				category:'Hrana Uscata Pisici',
				price	:5.3600,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-212',
				name	:'Royal Canin Feline Sterilised 37, 400 g',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:24.6078,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-375',
				name	:'ROYAL CANIN Feline Care Nutrition Hair&amp;Skin Care, plic hrană umedă pisici, piele și blană, (în sos), 1x85g',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:7.1517,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'PUR-13',
				name	:'Purina Cat Chow Pisica Adult cu Pui - 15 kg',
				brand	:'PURINA',
				category:'Hrana Uscata Pisici',
				price	:203.6500,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-194',
				name	:'Royal Canin Feline Digestive Care, 10 kg',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:376.4436,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-245',
				name	:'Royal Canin Hair &amp; Skin Care, 2 kg',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:132.6831,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'BRI-79',
				name	:'Brit Care Cat Fillets in Gravy With Savory Salmon 85 g',
				brand	:'Brit',
				category:'Hrana Uscata Pisici',
				price	:5.3600,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROM-21',
				name	:'Parakill 5 ml (100 picaturi)',
				brand	:'Romvac',
				category:'Hrana Uscata Pisici',
				price	:60.0800,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'EQU-4',
				name	:'Equilibrio Cats Adult pisici castrate, 7.5 kg',
				brand	:'Equilibrio',
				category:'Hrana Uscata Pisici',
				price	:191.9000,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-369',
				name	:'Royal Canin British Shorthair Adult hrana umeda pisica (in sos), 1 x 85 g',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:5.5068,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-229',
				name	:'Royal Canin Urinary Care, 10 kg',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:376.4436,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-200',
				name	:'Royal Canin Exigent Savour, 2 kg',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:110.0469,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'CHERI-6',
				name	:'Cherie Adult Urinary Cat Pui in Sos de Dovleac 80 g',
				brand	:'Cherie',
				category:'Hrana Uscata Pisici',
				price	:8.0400,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ZAZA-3',
				name	:'Hrana Uscata Completa pentru Pisici adulte, Zaza, Peste, 1 kg',
				brand	:'Zaza',
				category:'Hrana Uscata Pisici',
				price	:7.3470,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-2',
				name	:'Royal Canin Sensible 33, 2 KG',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:107.8707,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-4',
				name	:'Royal Canin Sensible 33, 10 KG',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:364.9041,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-355',
				name	:'Royal Canin Dental Care Adult hrana uscata pisica, reducerea formarii tartrului, 400 g',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:30.2808,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-366',
				name	:'Royal Canin Sterilised 7+ hrana uscata pisica sterilizata, 1.5 kg',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:88.9359,
				google_business_vertical: 'retail'
			}
		);
			items.push(
			{
				id		:'ROY-379',
				name	:'Royal Canin Appetite Control Care, hrana umeda pisici, adult sterilizat, reglarea apetitului, (in sos), 1 x85g',
				brand	:'Royal Canin',
				category:'Hrana Uscata Pisici',
				price	:7.1517,
				google_business_vertical: 'retail'
			}
		);
	
	gtag('event', 'view_item_list', {
					item_list_id: '6',
			item_list_name: 'Hrana Uscata Pisici',
				send_to	: 'AW-958567736',
		value	: 0,
		items	: [items]
	});
</script><script>	
	$(document).ready(function(){
		
		$(document).on('click', $GomagConfig.cartSummaryItemRemoveButton, function() {
			var productId = $(this).attr("data-product");
			var productSku = $(this).attr("data-productsku");
			var productPrice = $(this).attr("data-productprice");
			var productQty = $(this).attr("data-qty");
			
			gtag('event', 'remove_from_cart', {
					send_to	: 'AW-958567736',
					value	: parseFloat(productQty) * parseFloat(productPrice),
					items:[{
						id		: productSku,
						quantity: productQty,
						price	: productPrice		 
				}]
			})
			
		})
	
		$(document).on('click', $GomagConfig.checkoutItemRemoveButton, function() {
			
			var itemKey = $(this).attr('id').replace('__checkoutItemRemove','');
			var productId = $(this).data("product");
			var productSku = $(this).attr("productsku");
			var productPrice = $(this).attr("productprice");
			var productQty = $('#quantityToAdd_'+itemKey).val();
			
			gtag('event', 'remove_from_cart', {
				send_to	: 'AW-958567736',
				value	: parseFloat(productQty) * parseFloat(productPrice),
				items	:[{
					id		: productSku,
					quantity: productQty,
					price	: productPrice
				}]
			})
			
		})
	});		
	
</script>
<!-- Global site tag (gtag.js) - Google Analytics -->
<script async="" src="https://www.googletagmanager.com/gtag/js?id=G-2PE84NFTCZ"></script>
<script>
 
  gtag('js', new Date());

 
$.Gomag.bind('Cookie/Policy/Consent/Denied', function(){
	gtag('consent', 'update', {
		  'ad_storage': 'denied',
		  'ad_user_data': 'denied',
		  'ad_personalization': 'denied',
		  'analytics_storage': 'denied',
			'personalization_storage': 'denied',
			'functionality_storage': 'denied',
			'security_storage': 'denied'
		});
		})
$.Gomag.bind('Cookie/Policy/Consent/Granted', function(){
	gtag('consent', 'update', {
		  'ad_storage': 'granted',
		  'ad_user_data': 'granted',
		  'ad_personalization': 'granted',
		  'analytics_storage': 'granted',
			'personalization_storage': 'granted',
			'functionality_storage': 'granted',
			'security_storage': 'granted'
		});
		})
  gtag('config', 'G-2PE84NFTCZ', {allow_enhanced_conversions: true });
</script>
<script>
	function gaBuildProductVariant(product)
	{
		let _return = '';
		if(product.version != undefined)
		{
			$.each(product.version, function(i, a){
				_return += (_return == '' ? '' : ', ')+a.value;
			})
		}
		return _return;
	}

</script>
<script>
	$.Gomag.bind('Product/Add/To/Cart/After/Listing', function gaProductAddToCartLV4(event, data) {
		if(data.product !== undefined) {
			var gaProduct = false;
			if(typeof(gaProducts) != 'undefined' && gaProducts[data.product.id] != undefined)
			{
				gaProduct = gaProducts[data.product.id];

			}

			if(gaProduct == false)
			{
				gaProduct = {};
				gaProduct.item_id = data.product.id;
				gaProduct.currency = data.product.currency ? (String(data.product.currency).toLowerCase() == 'lei' ? 'RON' : data.product.currency) : 'RON';
				gaProduct.item_name =  data.product.sku ;
				gaProduct.item_variant= gaBuildProductVariant(data.product);
				gaProduct.item_brand = data.product.brand;
				gaProduct.item_category = data.product.category;

			}

			gaProduct.price = parseFloat(data.product.price).toFixed(2);
			gaProduct.quantity = data.product.productQuantity;
			gtag("event", "add_to_cart", {
				currency: gaProduct.currency,
				value: parseFloat(gaProduct.price) * parseFloat(gaProduct.quantity),
				items: [
					gaProduct
				]
			});

		}
	})
	$.Gomag.bind('Product/Add/To/Cart/After/Details', function gaProductAddToCartDV4(event, data){

		if(data.product !== undefined){

			var gaProduct = false;
			if(
				typeof(gaProducts) != 'undefined'
				&&
				gaProducts[data.product.id] != undefined
			)
			{
				var gaProduct = gaProducts[data.product.id];
			}

			if(gaProduct == false)
			{
				gaProduct = {};
				gaProduct.item_id = data.product.id;
				gaProduct.currency = data.product.currency ? (String(data.product.currency).toLowerCase() == 'lei' ? 'RON' : data.product.currency) : 'RON';
				gaProduct.item_name =  data.product.sku ;
				gaProduct.item_variant= gaBuildProductVariant(data.product);
				gaProduct.item_brand = data.product.brand;
				gaProduct.item_category = data.product.category;

			}

			gaProduct.price = parseFloat(data.product.price).toFixed(2);
			gaProduct.quantity = data.product.productQuantity;


			gtag("event", "add_to_cart", {
			  currency: gaProduct.currency,
			  value: parseFloat(gaProduct.price) * parseFloat(gaProduct.quantity),
			  items: [
				gaProduct
			  ]
			});
        }

	})
	 $.Gomag.bind('Product/Remove/From/Cart', function gaProductRemovedFromCartV4(event, data){
		var envData = $.Gomag.getEnvData();
		var products = envData.products;

		if(data.data.product !== undefined && products[data.data.product] !== undefined){


			var dataProduct = products[data.data.product];


			gaProduct = {};
			gaProduct.item_id = dataProduct.id;

			gaProduct.item_name =   dataProduct.sku ;
			gaProduct.currency = dataProduct.currency ? (String(dataProduct.currency).toLowerCase() == 'lei' ? 'RON' : dataProduct.currency) : 'RON';
			gaProduct.item_category = dataProduct.category;
			gaProduct.item_brand = dataProduct.brand;
			gaProduct.price = parseFloat(dataProduct.price).toFixed(2);
			gaProduct.quantity = data.data.quantity;
			gaProduct.item_variant= gaBuildProductVariant(dataProduct);
			gtag("event", "remove_from_cart", {
			  currency: gaProduct.currency,
			  value: parseFloat(gaProduct.price) * parseFloat(gaProduct.quantity),
			  items: [
				gaProduct
			  ]
			});
        }

	});

	 $.Gomag.bind('Cart/Quantity/Update', function gaCartQuantityUpdateV4(event, data){
		var envData = $.Gomag.getEnvData();
		var products = envData.products;
		if(!data.data.finalQuantity || !data.data.initialQuantity)
		{
			return false;
		}
		var dataProduct = products[data.data.product];
		if(dataProduct == undefined)
		{
			return false;
		}

		gaProduct = {};
		gaProduct.item_id = dataProduct.id;
		gaProduct.currency = dataProduct.currency ? (String(dataProduct.currency).toLowerCase() == 'lei' ? 'RON' : dataProduct.currency) : 'RON';
		gaProduct.item_name =  dataProduct.sku ;

		gaProduct.item_category = dataProduct.category;
		gaProduct.item_brand = dataProduct.brand;
		gaProduct.price = parseFloat(dataProduct.price).toFixed(2);
		gaProduct.item_variant= gaBuildProductVariant(dataProduct);
		if(parseFloat(data.data.initialQuantity) < parseFloat(data.data.finalQuantity))
		{
			var quantity = parseFloat(data.data.finalQuantity) - parseFloat(data.data.initialQuantity);
			gaProduct.quantity = quantity;

			gtag("event", "add_to_cart", {
			  currency: gaProduct.currency,
			  value: parseFloat(gaProduct.price) * parseFloat(gaProduct.quantity),
			  items: [
				gaProduct
			  ]
			});
		}
		else if(parseFloat(data.data.initialQuantity) > parseFloat(data.data.finalQuantity))
		{
			var quantity = parseFloat(data.data.initialQuantity) - parseFloat(data.data.finalQuantity);
			gaProduct.quantity = quantity;
			gtag("event", "remove_from_cart", {
			  currency: gaProduct.currency,
			  value: parseFloat(gaProduct.price) * parseFloat(gaProduct.quantity),
			  items: [
				gaProduct
			  ]
			});
		}

	});

</script>
<script>
function gmsc(name, value)
{
	if(value != undefined && value)
	{
		var expires = new Date();
		expires.setTime(expires.getTime() + parseInt(3600*24*1000*90));
		document.cookie = encodeURIComponent(name) + "=" + encodeURIComponent(value) + '; expires='+ expires.toUTCString() + "; path=/";
	}
}
let gmqs = window.location.search;
let gmup = new URLSearchParams(gmqs);
gmsc('g_sc', gmup.get('shop_campaign'));
gmsc('shop_utm_campaign', gmup.get('utm_campaign'));
gmsc('shop_utm_medium', gmup.get('utm_medium'));
gmsc('shop_utm_source', gmup.get('utm_source'));
</script><script defer="" src="https://attr-2p.com/aba641edd/clc/1.js"></script><!-- Facebook Pixel Code -->
				<script>
				!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
				n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
				n.push=n;n.loaded=!0;n.version="2.0";n.queue=[];t=b.createElement(e);t.async=!0;
				t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
				document,"script","//connect.facebook.net/en_US/fbevents.js");

				fbq("init", "299141791235044");
				fbq("track", "PageView");</script>
				<!-- End Facebook Pixel Code -->
				<script>
				$.Gomag.bind('User/Ajax/Data/Loaded', function(event, data){
					if(data != undefined && data.data != undefined)
					{
						var eventData = data.data;
						if(eventData.facebookUserData != undefined)
						{
							$('body').append(eventData.facebookUserData);
						}
					}
				})
				</script>
				<script>
	$.Gomag.bind('Product/Add/To/Cart/After/Listing', function(event, data){
		if(data.product !== undefined){
			gtag('event', 'add_to_cart', {
				send_to	: 'AW-958567736',
				value	: parseFloat(data.product.productQuantity) * parseFloat(data.product.price),
				items	:[{
					id		: data.product.sku,
					name	: data.product.name,
					brand	: data.product.brand,
					category: data.product.category,
					quantity: data.product.productQuantity,
					price	: data.product.price
				 
			}]
		   })
        }
	})
	$.Gomag.bind('Product/Add/To/Cart/After/Details', function(event, data){
		
		if(data.product !== undefined){
			gtag('event', 'add_to_cart', {
				send_to: 'AW-958567736',
				value: parseFloat(data.product.productQuantity) * parseFloat(data.product.price),
				items: [{
					id: data.product.sku,
					name		: data.product.name,
					brand		: data.product.brand,
					category	: data.product.category,
					quantity	: data.product.productQuantity,
					price		: data.product.price
				}]	
			})
		}
	})
   
</script><!-- Hotjar Tracking Code for www.petmax.ro -->
<script>
    (function(h,o,t,j,a,r){
        h.hj=h.hj||function(){(h.hj.q=h.hj.q||[]).push(arguments)};
        h._hjSettings={hjid:1889216,hjsv:6};
        a=o.getElementsByTagName('head')[0];
        r=o.createElement('script');r.async=1;
        r.src=t+h._hjSettings.hjid+j+h._hjSettings.hjsv;
        a.appendChild(r);
    })(window,document,'https://static.hotjar.com/c/hotjar-','.js?sv=');
</script><script async="" src="https://static.hotjar.com/c/hotjar-1889216.js?sv=6"></script> <meta name="google-site-verification" content="o6v41tFJzmigXqAGEO5xNuE0V5baR6_QPo4tqR48AHk">					
		
	<script async="" src="https://script.hotjar.com/modules.79484904679daf64371c.js" charset="utf-8"></script><script type="text/javascript" async="" src="https://googleads.g.doubleclick.net/pagead/viewthroughconversion/25987833-3/?random=1759678584855&amp;cv=9&amp;fst=1759678584855&amp;num=1&amp;guid=ON&amp;resp=GooglemKTybQhCsO&amp;eid=375603261%2C466465925%2C512247838%2C658953496&amp;u_h=960&amp;u_w=1707&amp;ig=1&amp;data=ecomm_prodid%3DVET-92%2CROY-213%2CROY-223%2CPUR-14%2CVET-47%2CBRI-77%2CROY-212%2CROY-375%2CPUR-13%2CROY-194%2CROY-245%2CBRI-79%2CROM-21%2CEQU-4%2CROY-369%2CROY-229%2CROY-200%2CCHERI-6%2CZAZA-3%2CROY-2%2CROY-4%2CROY-355%2CROY-366%2CROY-379%3Bdynx_itemid%3DVET-92%2CROY-213%2CROY-223%2CPUR-14%2CVET-47%2CBRI-77%2CROY-212%2CROY-375%2CPUR-13%2CROY-194%2CROY-245%2CBRI-79%2CROM-21%2CEQU-4%2CROY-369%2CROY-229%2CROY-200%2CCHERI-6%2CZAZA-3%2CROY-2%2CROY-4%2CROY-355%2CROY-366%2CROY-379%3Becomm_pagetype%3Dcategory%3Becomm_totalvalue%3D18.3755%2C84.5997%2C28.3185%2C202.65%2C77.6425%2C5.36%2C24.6078%2C7.1517%2C203.65%2C376.4436%2C132.6831%2C5.36%2C60.08%2C191.9%2C5.5068%2C376.4436%2C110.0469%2C8.04%2C7.347%2C107.8707%2C364.9041%2C30.2808%2C88.9359%2C7.1517&amp;frm=0&amp;url=https%3A%2F%2Fwww.petmax.ro%2Fhrana-uscata-pisici&amp;ref=https%3A%2F%2Fwww.petmax.ro%2Fcum-cumpar&amp;tiba=Hrana%20uscata%20pentru%20pisici%20-%20PetMax.ro&amp;hn=www.googleadservices.com&amp;rfmt=3&amp;fmt=4"></script><style type="text/css" data-fbcssmodules="css:fb.css.base css:fb.css.dialog css:fb.css.iframewidget">.fb_hidden{position:absolute;top:-10000px;z-index:10001}.fb_reposition{overflow:hidden;position:relative}.fb_invisible{display:none}.fb_reset{background:none;border:0px;border-spacing:0;color:#000;cursor:auto;direction:ltr;font-family:lucida grande,tahoma,verdana,arial,sans-serif;font-size:11px;font-style:normal;font-variant:normal;font-weight:400;letter-spacing:normal;line-height:1;margin:0;overflow:visible;padding:0;text-align:left;text-decoration:none;text-indent:0;text-shadow:none;text-transform:none;visibility:visible;white-space:normal;word-spacing:normal}.fb_reset>div{overflow:hidden}@keyframes fb_transform{0%{opacity:0;transform:scale(.95)}to{opacity:1;transform:scale(1)}}.fb_animate{animation:fb_transform .3s forwards}

.fb_hidden{position:absolute;top:-10000px;z-index:10001}.fb_reposition{overflow:hidden;position:relative}.fb_invisible{display:none}.fb_reset{background:none;border:0px;border-spacing:0;color:#000;cursor:auto;direction:ltr;font-family:lucida grande,tahoma,verdana,arial,sans-serif;font-size:11px;font-style:normal;font-variant:normal;font-weight:400;letter-spacing:normal;line-height:1;margin:0;overflow:visible;padding:0;text-align:left;text-decoration:none;text-indent:0;text-shadow:none;text-transform:none;visibility:visible;white-space:normal;word-spacing:normal}.fb_reset>div{overflow:hidden}@keyframes fb_transform{0%{opacity:0;transform:scale(.95)}to{opacity:1;transform:scale(1)}}.fb_animate{animation:fb_transform .3s forwards}

.fb_dialog{background:#525252b3;position:absolute;top:-10000px;z-index:10001}.fb_dialog_advanced{border-radius:8px;padding:10px}.fb_dialog_content{background:#fff;color:#373737}.fb_dialog_close_icon{background:url(https://connect.facebook.net/rsrc.php/v4/yq/r/IE9JII6Z1Ys.png) no-repeat scroll 0 0 transparent;cursor:pointer;display:block;height:15px;position:absolute;right:18px;top:17px;width:15px}.fb_dialog_mobile .fb_dialog_close_icon{left:5px;right:auto;top:5px}.fb_dialog_padding{background-color:transparent;position:absolute;width:1px;z-index:-1}.fb_dialog_close_icon:hover{background:url(https://connect.facebook.net/rsrc.php/v4/yq/r/IE9JII6Z1Ys.png) no-repeat scroll 0 -15px transparent}.fb_dialog_close_icon:active{background:url(https://connect.facebook.net/rsrc.php/v4/yq/r/IE9JII6Z1Ys.png) no-repeat scroll 0 -30px transparent}.fb_dialog_iframe{line-height:0}.fb_dialog_content .dialog_title{background:#6d84b4;border:1px solid #365899;color:#fff;font-size:14px;font-weight:700;margin:0}.fb_dialog_content .dialog_title>span{background:url(https://connect.facebook.net/rsrc.php/v4/yd/r/Cou7n-nqK52.gif) no-repeat 5px 50%;float:left;padding:5px 0 7px 26px}body.fb_hidden{height:100%;left:0;margin:0;overflow:visible;position:absolute;top:-10000px;transform:none;width:100%}.fb_dialog.fb_dialog_mobile.loading{background:url(https://connect.facebook.net/rsrc.php/v4/ya/r/3rhSv5V8j3o.gif) #fff no-repeat 50% 50%;min-height:100%;min-width:100%;overflow:hidden;position:absolute;top:0;z-index:10001}.fb_dialog.fb_dialog_mobile.loading.centered{background:none;height:auto;min-height:initial;min-width:initial;width:auto}.fb_dialog.fb_dialog_mobile.loading.centered #fb_dialog_loader_spinner{width:100%}.fb_dialog.fb_dialog_mobile.loading.centered .fb_dialog_content{background:none}.loading.centered #fb_dialog_loader_close{clear:both;color:#fff;display:block;font-size:18px;padding-top:20px}#fb-root #fb_dialog_ipad_overlay{background:#0006;inset:0;min-height:100%;position:absolute;width:100%;z-index:10000}#fb-root #fb_dialog_ipad_overlay.hidden{display:none}.fb_dialog.fb_dialog_mobile.loading iframe{visibility:hidden}.fb_dialog_mobile .fb_dialog_iframe{position:sticky;top:0}.fb_dialog_content .dialog_header{background:linear-gradient(from(#738aba),to(#2c4987));border-bottom:1px solid;border-color:#043b87;box-shadow:#fff 0 1px 1px -1px inset;color:#fff;font:700 14px Helvetica,sans-serif;text-overflow:ellipsis;text-shadow:rgba(0,30,84,.296875) 0px -1px 0px;vertical-align:middle;white-space:nowrap}.fb_dialog_content .dialog_header table{height:43px;width:100%}.fb_dialog_content .dialog_header td.header_left{font-size:12px;padding-left:5px;vertical-align:middle;width:60px}.fb_dialog_content .dialog_header td.header_right{font-size:12px;padding-right:5px;vertical-align:middle;width:60px}.fb_dialog_content .touchable_button{background:linear-gradient(from(#4267B2),to(#2a4887));background-clip:padding-box;border:1px solid #29487d;border-radius:3px;display:inline-block;line-height:18px;margin-top:3px;max-width:85px;padding:4px 12px;position:relative}.fb_dialog_content .dialog_header .touchable_button input{background:none;border:none;color:#fff;font:700 12px Helvetica,sans-serif;margin:2px -12px;padding:2px 6px 3px;text-shadow:rgba(0,30,84,.296875) 0px -1px 0px}.fb_dialog_content .dialog_header .header_center{color:#fff;font-size:16px;font-weight:700;line-height:18px;text-align:center;vertical-align:middle}.fb_dialog_content .dialog_content{background:url(https://connect.facebook.net/rsrc.php/v4/y9/r/jKEcVPZFk-2.gif) no-repeat 50% 50%;border:1px solid #4A4A4A;border-bottom:0;border-top:0;height:150px}.fb_dialog_content .dialog_footer{background:#f5f6f7;border:1px solid #4A4A4A;border-top-color:#ccc;height:40px}#fb_dialog_loader_close{float:left}.fb_dialog.fb_dialog_mobile .fb_dialog_close_icon{visibility:hidden}#fb_dialog_loader_spinner{animation:rotateSpinner 1.2s linear infinite;background-color:transparent;background-image:url(https://connect.facebook.net/rsrc.php/v4/yD/r/t-wz8gw1xG1.png);background-position:50% 50%;background-repeat:no-repeat;height:24px;width:24px}@keyframes rotateSpinner{0%{transform:rotate(0)}to{transform:rotate(360deg)}}

.fb_iframe_widget{display:inline-block;position:relative}.fb_iframe_widget span{display:inline-block;position:relative;text-align:justify}.fb_iframe_widget iframe{position:absolute}.fb_iframe_widget_fluid_desktop,.fb_iframe_widget_fluid_desktop span,.fb_iframe_widget_fluid_desktop iframe{max-width:100%}.fb_iframe_widget_fluid_desktop iframe{min-width:220px;position:relative}.fb_iframe_widget_lift{z-index:1}.fb_iframe_widget_fluid{display:inline}.fb_iframe_widget_fluid span{width:100%}
</style><script type="text/javascript" async="" src="https://googleads.g.doubleclick.net/pagead/viewthroughconversion/958567736/?random=1759678585207&amp;cv=11&amp;fst=1759678585207&amp;bg=ffffff&amp;guid=ON&amp;async=1&amp;en=gtag.config&amp;gtm=45be5a11v9179042642za200zb831808029zd831808029xec&amp;gcd=13t3t3t2t5l1&amp;dma_cps=syphamo&amp;dma=1&amp;tag_exp=101509157~102015666~103116026~103200004~103233427~104527907~104528501~104684208~104684211~104948813~115480709~115616986~115834636~115834638&amp;u_w=1707&amp;u_h=960&amp;url=https%3A%2F%2Fwww.petmax.ro%2Fhrana-uscata-pisici&amp;ref=https%3A%2F%2Fwww.petmax.ro%2Fcum-cumpar&amp;frm=0&amp;tiba=Hrana%20uscata%20pentru%20pisici%20-%20PetMax.ro&amp;hn=www.googleadservices.com&amp;npa=0&amp;pscdl=noapi&amp;auid=1422279519.1758119720&amp;uaa=x86&amp;uab=64&amp;uafvl=Chromium%3B140.0.7339.186%7CNot%253DA%253FBrand%3B24.0.0.0%7CMicrosoft%2520Edge%3B140.0.3485.81&amp;uamb=0&amp;uam=&amp;uap=Windows&amp;uapv=19.0.0&amp;uaw=0&amp;data=event%3Dgtag.config&amp;rfmt=3&amp;fmt=4"></script><script type="text/javascript" async="" src="https://googleads.g.doubleclick.net/pagead/viewthroughconversion/958567736/?random=1759678585228&amp;cv=11&amp;fst=1759678585228&amp;bg=ffffff&amp;guid=ON&amp;async=1&amp;en=view_item_list&amp;gtm=45be5a11v9179042642za200zb831808029zd831808029xec&amp;gcd=13t3t3t2t5l1&amp;dma_cps=syphamo&amp;dma=1&amp;tag_exp=101509157~102015666~103116026~103200004~103233427~104527907~104528501~104684208~104684211~104948813~115480709~115616986~115834636~115834638&amp;u_w=1707&amp;u_h=960&amp;url=https%3A%2F%2Fwww.petmax.ro%2Fhrana-uscata-pisici&amp;ref=https%3A%2F%2Fwww.petmax.ro%2Fcum-cumpar&amp;frm=0&amp;tiba=Hrana%20uscata%20pentru%20pisici%20-%20PetMax.ro&amp;value=0&amp;hn=www.googleadservices.com&amp;npa=0&amp;pscdl=noapi&amp;auid=1422279519.1758119720&amp;uaa=x86&amp;uab=64&amp;uafvl=Chromium%3B140.0.7339.186%7CNot%253DA%253FBrand%3B24.0.0.0%7CMicrosoft%2520Edge%3B140.0.3485.81&amp;uamb=0&amp;uam=&amp;uap=Windows&amp;uapv=19.0.0&amp;uaw=0&amp;data=event%3Dview_item_list%3Bitem_list_id%3D6%3Bitem_list_name%3DHrana%20Uscata%20Pisici&amp;rfmt=3&amp;fmt=4"></script><script type="text/javascript" async="" src="https://retargeting.newsmanapp.com/js/retargeting/nzm_custom_92018-5283-000000000000000000000000-2b42ec84bdc085317fb6cd9e9e578ca9.js?st=2025093001"></script><script type="text/javascript" async="" src="https://retargeting.newsmanapp.com/js/retargeting/ecommerce.js?st=2025093001"></script><script charset="utf-8" src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-2d0d2b7c.js"></script><script charset="utf-8" src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-2d224aff.js"></script><script charset="utf-8" src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-2d0aef27.js"></script><script charset="utf-8" src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-2d0b383d.js"></script><script charset="utf-8" src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-2d0da3af.js"></script><script charset="utf-8" src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-4fe9d5dd.js"></script><script charset="utf-8" src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-7941cc06.js"></script><script charset="utf-8" src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-6289ff8e.js"></script><script charset="utf-8" src="https://embed.tawk.to/_s/v4/app/68db732a75e/js/twk-chunk-2d0c8092.js"></script><style type="text/css">#vfap9euifhak1759678585715 {outline:none !important;
visibility:visible !important;
resize:none !important;
box-shadow:none !important;
overflow:visible !important;
background:none !important;
opacity:1 !important;
filter:alpha(opacity=100) !important;
-ms-filter:progid:DXImageTransform.Microsoft.Alpha(Opacity 1}) !important;
-mz-opacity:1 !important;
-khtml-opacity:1 !important;
top:auto !important;
right:0px !important;
bottom:0px !important;
left:auto !important;
position:fixed !important;
border:0 !important;
min-height:0px  !important;
min-width:0px  !important;
max-height:none  !important;
max-width:none  !important;
padding:0px !important;
margin:0px !important;
-moz-transition-property:none !important;
-webkit-transition-property:none !important;
-o-transition-property:none !important;
transition-property:none !important;
transform:none !important;
-webkit-transform:none !important;
-ms-transform:none !important;
width:auto !important;
height:auto  !important;
display:none !important;
z-index:2000000000 !important;
background-color:transparent !important;
cursor:none !important;
float:none !important;
border-radius:unset !important;
pointer-events:auto !important;
clip:auto !important;
color-scheme:light !important;}#vfap9euifhak1759678585715.widget-hidden {display: none !important;}#vfap9euifhak1759678585715.widget-visible {display: block !important;}
@media print{
 #vfap9euifhak1759678585715.widget-visible { 
display: none !important;
 }
}</style><script type="text/javascript" async="" src="https://retargeting.newsmanapp.com/js/retargeting/modal_92018-5283-000000000000000000000000-2b42ec84bdc085317fb6cd9e9e578ca9.js?st=2025093001"></script><style type="text/css">.tawk-button-hover[data-v-2fc2d95d]:focus,.tawk-button-hover[data-v-2fc2d95d]:hover{background-color:hsla(0,0%,100%,.2)!important;border-radius:5px!important}</style><style type="text/css">@keyframes tawkMaxOpen{0%{opacity:0;transform:translate(0, 30px);;}to{opacity:1;transform:translate(0, 0px);}}@-moz-keyframes tawkMaxOpen{0%{opacity:0;transform:translate(0, 30px);;}to{opacity:1;transform:translate(0, 0px);}}@-webkit-keyframes tawkMaxOpen{0%{opacity:0;transform:translate(0, 30px);;}to{opacity:1;transform:translate(0, 0px);}}#c7b7tjsa8n5c1759678586435.open{animation : tawkMaxOpen .25s ease!important;}@keyframes tawkMaxClose{from{opacity: 1;transform:translate(0, 0px);;}to{opacity: 0;transform:translate(0, 30px);;}}@-moz-keyframes tawkMaxClose{from{opacity: 1;transform:translate(0, 0px);;}to{opacity: 0;transform:translate(0, 30px);;}}@-webkit-keyframes tawkMaxClose{from{opacity: 1;transform:translate(0, 0px);;}to{opacity: 0;transform:translate(0, 30px);;}}#c7b7tjsa8n5c1759678586435.closed{animation: tawkMaxClose .25s ease!important}</style></head>

	<body class="" style="margin-top: 0px;">

		<script>
			function _addCss(url, attribute, value, loaded){
				var _s = document.createElement('link');
				_s.rel = 'stylesheet';
				_s.href = url;
				_s.type = 'text/css';
				if(attribute)
				{
					_s.setAttribute(attribute, value)
				}
				if(loaded){
					_s.onload = function(){
						var dom = document.getElementsByTagName('body')[0];
						//dom.classList.remove('loading');
					}
				}
				var _st = document.getElementsByTagName('link')[0];
				_st.parentNode.insertBefore(_s, _st);
			}
			//_addCss('https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300;0,400;0,600;0,700;1,300;1,400&display=swap');
			_addCss('https://gomagcdn.ro/themes/_fonts/Open-Sans.css');

		</script>
		<script>
				/*setTimeout(
				  function()
				  {
				   document.getElementsByTagName('body')[0].classList.remove('loading');
				  }, 1000);*/
		</script>
									<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-N4XP38F"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->					
					<div id="fb-root" class=" fb_reset"><div style="position: absolute; top: -10000px; width: 0px; height: 0px;"><div></div></div></div>
						<script>
			window.fbAsyncInit = function() {
			FB.init({
			appId : '492889641423322',
			autoLogAppEvents : true,
			xfbml : true,
			version : 'v12.0'
			});
			};
			</script>
			<script async="" defer="" crossorigin="anonymous" src="https://connect.facebook.net/ro_RO/sdk.js"></script>
					
		<div class="main-menu mm-mobile-menu"><div class="mm-menu-head"><div class="-g-user-icon">
		<a href="https://www.petmax.ro/inregistrare" aria-label="Intra in cont" data-pageid="15">
		<i class="fa fa-user-o" aria-hidden="true"></i>
		<span>Intra in cont</span>
	</a>
</div><div class="flag-holder"></div><i class="fa fa-close menu-close"></i></div><ul class="
			nav-menu base-menu container-h
			
			
		">

		

			
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/hrana-accesorii-caini" class="  " rel="  " title="Caini" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Caini</span>
						
				</a><i class="fa fa-angle-down mm-btn-next" data-id="drop_1"></i>

									
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/hrana-accesorii-pisici" class="  " rel="  " title="Pisici" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Pisici</span>
						
				</a><i class="fa fa-angle-down mm-btn-next" data-id="drop_2"></i>

									
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/pasari-hrana-produse" class="  " rel="  " title="Pasari" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Pasari</span>
						
				</a><i class="fa fa-angle-down mm-btn-next" data-id="drop_3"></i>

									
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/reptile" class="  " rel="  " title="Reptile" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Reptile</span>
						
				</a><i class="fa fa-angle-down mm-btn-next" data-id="drop_4"></i>

									
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/rozatoare" class="  " rel="  " title="Rozatoare" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Rozatoare</span>
						
				</a><i class="fa fa-angle-down mm-btn-next" data-id="drop_5"></i>

									
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/pesti-hrana-accesorii" class="  " rel="  " title="Pesti" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Pesti</span>
						
				</a><i class="fa fa-angle-down mm-btn-next" data-id="drop_6"></i>

									
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/produse-veterinare-animale-ferma" class="  " rel="  " title="Animale ferma" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Animale ferma</span>
						
				</a><i class="fa fa-angle-down mm-btn-next" data-id="drop_7"></i>

									
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/produse-fitosanitare" class="  " rel="  " title="Fitosanitare" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Fitosanitare</span>
						
				</a><i class="fa fa-angle-down mm-btn-next" data-id="drop_8"></i>

									
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/promotii-hrana-farmacie-animale" class="  " rel="  " title="Promotii" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Promotii</span>
						
				</a><i class="fa fa-angle-down mm-btn-next" data-id="drop_9"></i>

									
									
		</li>
						
		

	
		<li class="menu-drop __GomagSM   ">

			<a href="https://www.petmax.ro/blog" rel="  " title="Blog" data-gomag="" data-block="mainMenuD" data-pageid="89" class=" ">
								Blog
							</a>
					</li>
	
		
	</ul><div class="mm-menu-footer"><div class="contact-phone">
			<a href="tel:0215558662" aria-label="Contacteaza-ne" data-pageid="3">
				<i class="fa fa-phone" aria-hidden="true"></i>
									<span class="count-phone">1</span>
								<span>0215558662</span>
			</a>
		
			<a href="tel:0770746657" aria-label="Contacteaza-ne" data-pageid="3">
				<i class="fa fa-phone" aria-hidden="true"></i>
				<span class="count-phone">2</span>
				<span>0770746657</span>
			</a>
		</div></div><div class="menu-dd column3 no-sub" id="drop_1"><div class="mm-drop-head"><i class="fa fa-angle-left mm-btn-prev"></i>
											Caini
						
				</div>
										<ul class="clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-uscata-caini" class="title    " rel="  " title="Hrana Uscata Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Uscata Caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-umeda-caini" class="title    " rel="  " title="Hrana Umeda Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Umeda Caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/diete-veterinare-caini" class="title    " rel="  " title="Diete veterinare caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Diete veterinare caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/recompense-delicioase-caini" class="title    " rel="  " title="Recompense delicioase" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Recompense delicioase
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-medicamente-caini" class="title    " rel="  " title="Farmacie Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Caini
												</a>
											</p>
																																															<a href="https://www.petmax.ro/dermatologice-caini" rel="  " title="Dermatologice Caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Dermatologice Caini</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-cardio-caini" rel="  " title="Afectiuni cardio" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni cardio</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-digestive-caini" rel="  " title="Afectiuni Digestive" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Digestive</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-hepatice-caini" rel="  " title="Afectiuni Hepatice" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Hepatice</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-renale-urinare-caini" rel="  " title="Afectiuni Renale / Urinare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Renale / Urinare</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-sistem-nervos-caini" rel="  " title="Afectiuni sistem nervos" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni sistem nervos</span>
													</a>
																									<a href="https://www.petmax.ro/antibiotice-orale-caini" rel="  " title="Antibiotice Orale" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antibiotice Orale</span>
													</a>
																									<a href="https://www.petmax.ro/antiinflamatoare-caini" rel="  " title="Antiinflamatoare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antiinflamatoare</span>
													</a>
																									<a href="https://www.petmax.ro/antiparazitare-interne-externe-caini" rel="  " title="Antiparazitare interne si externe" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antiparazitare interne si externe</span>
													</a>
																									<a href="https://www.petmax.ro/articulatii-caini-suplimente" rel="  " title="Articulatii" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Articulatii</span>
													</a>
																									<a href="https://www.petmax.ro/diverse-produse-farmacie-caini" rel="  " title="Diverse caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Diverse caini</span>
													</a>
																									<a href="https://www.petmax.ro/orl-caini" rel="  " title="ORL Caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>ORL Caini</span>
													</a>
																									<a href="https://www.petmax.ro/suplimente-nutritive-vitamine-caini" rel="  " title="Suplimente nutritive, vitamine" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Suplimente nutritive, vitamine</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/lapte-praf-caini" class="title    " rel="  " title="Lapte Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Lapte Caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-economica-caini" class="title    " rel="  " title="Hrana economica caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana economica caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/accesorii-caini" class="title    " rel="  " title="Accesorii caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Accesorii caini
												</a>
											</p>
																																															<a href="https://www.petmax.ro/botnite" rel="  " title="Botnite" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Botnite</span>
													</a>
																									<a href="https://www.petmax.ro/castroane-boluri-apa-mancare-caini" rel="  " title="Castroane si boluri pentru apa si mancare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Castroane si boluri pentru apa si mancare</span>
													</a>
																									<a href="https://www.petmax.ro/custi-transport-caini" rel="  " title="Custi transport - Caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Custi transport - Caini</span>
													</a>
																									<a href="https://www.petmax.ro/hamuri-lese-si-zgarzi" rel="  " title="Hamuri, Lese si Zgarzi" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Hamuri, Lese si Zgarzi</span>
													</a>
																									<a href="https://www.petmax.ro/jucarii-caini" rel="  " title="Jucarii caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Jucarii caini</span>
													</a>
																									<a href="https://www.petmax.ro/paturi-perne-si-cosuri-pentru-caini" rel="  " title="Paturi, perne si cosuri pentru caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Paturi, perne si cosuri pentru caini</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-si-ingrijire-caini" class="title    " rel="  " title="Igiena si ingrijire caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena si ingrijire caini
												</a>
											</p>
																																															<a href="https://www.petmax.ro/sampoane-si-balsamuri-caini" rel="  " title="Sampoane si Balsamuri" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Sampoane si Balsamuri</span>
													</a>
																									<a href="https://www.petmax.ro/servetele-umede-caini" rel="  " title="Servetele Umede" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Servetele Umede</span>
													</a>
																									<a href="https://www.petmax.ro/covorase-absorbante-caini" rel="  " title="Covorase absorbante" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Covorase absorbante</span>
													</a>
																									<a href="https://www.petmax.ro/curatare-ochi-caini" rel="  " title="Curatare Ochi" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Curatare Ochi</span>
													</a>
																									<a href="https://www.petmax.ro/igiena-catel" rel="  " title="Igiena Catel" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Igiena Catel</span>
													</a>
																									<a href="https://www.petmax.ro/igiena-interior-caini" rel="  " title="Igiena Interior" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Igiena Interior</span>
													</a>
																									<a href="https://www.petmax.ro/perii-si-descalcitoare-caini" rel="  " title="Perii si descalcitoare caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Perii si descalcitoare caini</span>
													</a>
																									<a href="https://www.petmax.ro/solutii-atractante-caini" rel="  " title="Solutii Atractante si repelente" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Solutii Atractante si repelente</span>
													</a>
																							
										</div>
									</li>
																													</ul>
																	</div><div class="menu-dd column3 no-sub" id="drop_2"><div class="mm-drop-head"><i class="fa fa-angle-left mm-btn-prev"></i>
											Pisici
						
				</div>
										<ul class="clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-uscata-pisici" class="title  -g-active-menu  " rel="  " title="Hrana Uscata Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Uscata Pisici
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-umeda-pisici" class="title    " rel="  " title="Hrana Umeda" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Umeda
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/diete-veterinare-pisici" class="title    " rel="  " title="Diete veterinare pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Diete veterinare pisici
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/lapte-praf-pisici" class="title    " rel="  " title="Lapte Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Lapte Pisici
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-veterinara-pisici" class="title    " rel="  " title="Farmacie Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Pisici
												</a>
											</p>
																																															<a href="https://www.petmax.ro/dermatologice-pisici" rel="  " title="Dermatologice Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Dermatologice Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-cardio-pisici" rel="  " title="Afectiuni Cardio" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Cardio</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-digestive-pisica" rel="  " title="Afectiuni Digestive Pisica" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Digestive Pisica</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-hepatice-pisici" rel="  " title="Afectiuni Hepatice" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Hepatice</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-renale-urinare-pisici" rel="  " title="Afectiuni Renale / Urinare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Renale / Urinare</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-sistem-nervos-pisici" rel="  " title="Afectiuni sistem nervos" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni sistem nervos</span>
													</a>
																									<a href="https://www.petmax.ro/antibiotice-orale-pisici" rel="  " title="Antibiotice Orale" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antibiotice Orale</span>
													</a>
																									<a href="https://www.petmax.ro/antiinflamatoare-pisici" rel="  " title="Antiinflamatoare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antiinflamatoare</span>
													</a>
																									<a href="https://www.petmax.ro/antiparazitare-interne-externe-pisici" rel="  " title="Antiparazitare interne si externe" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antiparazitare interne si externe</span>
													</a>
																									<a href="https://www.petmax.ro/medicamente-articulatii-pisici" rel="  " title="Articulatii" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Articulatii</span>
													</a>
																									<a href="https://www.petmax.ro/produse-farmaceutice-pisici" rel="  " title="Diverse pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Diverse pisici</span>
													</a>
																									<a href="https://www.petmax.ro/orl-pisici" rel="  " title="ORL Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>ORL Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/suplimente-nutritive-vitamine-pisici" rel="  " title="Suplimente nutritive, vitamine" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Suplimente nutritive, vitamine</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-si-ingrijire-pisici" class="title    " rel="  " title="Igiena si ingrijire pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena si ingrijire pisici
												</a>
											</p>
																																															<a href="https://www.petmax.ro/asternut-litiera-nisip-silicat" rel="  " title="Asternut litiera / Nisip / Silicat" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Asternut litiera / Nisip / Silicat</span>
													</a>
																									<a href="https://www.petmax.ro/curatare-ochi-pisici" rel="  " title="Curatare Ochi" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Curatare Ochi</span>
													</a>
																									<a href="https://www.petmax.ro/igiena-interior-pisici" rel="  " title="Igiena Interior" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Igiena Interior</span>
													</a>
																									<a href="https://www.petmax.ro/igiena-pisici" rel="  " title="Igiena Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Igiena Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/perii-si-descalcitoare-pisici" rel="  " title="Perii si descalcitoare pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Perii si descalcitoare pisici</span>
													</a>
																									<a href="https://www.petmax.ro/sampoane-si-balsamuri-pisici" rel="  " title="Sampoane si Balsamuri" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Sampoane si Balsamuri</span>
													</a>
																									<a href="https://www.petmax.ro/solutii-atractante-repelente-pisici" rel="  " title="Solutii Atractante si repelente" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Solutii Atractante si repelente</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/accesorii-pisici" class="title    " rel="  " title="Accesorii Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Accesorii Pisici
												</a>
											</p>
																																															<a href="https://www.petmax.ro/ansambluri-de-joaca-sisaluri" rel="  " title="Ansambluri de joaca, sisaluri" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Ansambluri de joaca, sisaluri</span>
													</a>
																									<a href="https://www.petmax.ro/castroane-boluri-apa-mancare-pisici" rel="  " title="Castroane si boluri pentru apa si mancare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Castroane si boluri pentru apa si mancare</span>
													</a>
																									<a href="https://www.petmax.ro/custi-transport-pisici" rel="  " title="Custi transport - Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Custi transport - Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/jucarii-pisici" rel="  " title="Jucarii Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Jucarii Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/lese-hamuri-si-zgarzi" rel="  " title="Lese, Hamuri si Zgarzi" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Lese, Hamuri si Zgarzi</span>
													</a>
																									<a href="https://www.petmax.ro/paturi-perne-si-cosuri-pentru-pisici" rel="  " title="Paturi, perne si cosuri pentru pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Paturi, perne si cosuri pentru pisici</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/recompense-delicioase-pisici" class="title    " rel="  " title="Recompense Delicioase" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Recompense Delicioase
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div><div class="menu-dd column1 no-sub" id="drop_3"><div class="mm-drop-head"><i class="fa fa-angle-left mm-btn-prev"></i>
											Pasari
						
				</div>
										<ul class="clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-pasari-batoane" class="title    " rel="  " title="Hrana si Batoane Pasari" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana si Batoane Pasari
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-pasari-exotice" class="title    " rel="  " title="Farmacie Pasari Exotice" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Pasari Exotice
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div><div class="menu-dd column1 no-sub" id="drop_4"><div class="mm-drop-head"><i class="fa fa-angle-left mm-btn-prev"></i>
											Reptile
						
				</div>
										<ul class="clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-reptile" class="title    " rel="  " title="Farmacie reptile" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie reptile
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-reptile" class="title    " rel="  " title="Hrana Reptile" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Reptile
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-reptile" class="title    " rel="  " title="Igiena Reptile" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena Reptile
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div><div class="menu-dd column1 no-sub" id="drop_5"><div class="mm-drop-head"><i class="fa fa-angle-left mm-btn-prev"></i>
											Rozatoare
						
				</div>
										<ul class="clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-rozatoare" class="title    " rel="  " title="Hrana Rozatoare" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Rozatoare
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-rozatoare" class="title    " rel="  " title="Farmacie rozatoare" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie rozatoare
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div><div class="menu-dd column1 no-sub" id="drop_6"><div class="mm-drop-head"><i class="fa fa-angle-left mm-btn-prev"></i>
											Pesti
						
				</div>
										<ul class="clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-pesti" class="title    " rel="  " title="Farmacie Pesti" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Pesti
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-pesti" class="title    " rel="  " title="Hrana Pesti" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Pesti
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-pesti" class="title    " rel="  " title="Igiena Pesti" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena Pesti
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div><div class="menu-dd column1 no-sub" id="drop_7"><div class="mm-drop-head"><i class="fa fa-angle-left mm-btn-prev"></i>
											Animale ferma
						
				</div>
										<ul class="clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/echipamente-protectie-ferma" class="title    " rel="  " title="Echipamente protectie ferma" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Echipamente protectie ferma
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-bovine" class="title    " rel="  " title="Farmacie Bovine" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Bovine
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-cai" class="title    " rel="  " title="Farmacie cai" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie cai
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-ovine" class="title    " rel="  " title="Farmacie Ovine" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Ovine
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-pasari" class="title    " rel="  " title="Farmacie pasari" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie pasari
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-suine" class="title    " rel="  " title="Farmacie Suine" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Suine
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-adaposturi" class="title    " rel="  " title="Igiena Adaposturi" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena Adaposturi
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/ingrijire-cai" class="title    " rel="  " title="Ingrijire cai" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Ingrijire cai
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div><div class="menu-dd column1 no-sub" id="drop_8"><div class="mm-drop-head"><i class="fa fa-angle-left mm-btn-prev"></i>
											Fitosanitare
						
				</div>
										<ul class="clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/combatere-daunatori" class="title    " rel="  " title="Combatere daunatori" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Combatere daunatori
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/combatere-muste" class="title    " rel="  " title="Combatere muste" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Combatere muste
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/combatere-soareci" class="title    " rel="  " title="Combatere Soareci" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Combatere Soareci
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/insecticid-gandaci" class="title    " rel="  " title="Insecticid Gandaci" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Insecticid Gandaci
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div><div class="menu-dd column1 no-sub" id="drop_9"><div class="mm-drop-head"><i class="fa fa-angle-left mm-btn-prev"></i>
											Promotii
						
				</div>
										<ul class="clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/promotii-hrana-farmacie-caini" class="title    " rel="  " title="Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/promotii-hrana-farmacie-pisici" class="title    " rel="  " title="Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Pisici
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/super-reduceri" class="title    " rel="  " title="Super Reduceri" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Super Reduceri
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div></div><div class="filter-group mm-nav-filter" id="nav-filter"><div class="mm-filter-head">Filtre</div>
				<div class="filter-holder">
															
					
		
			
																																					<div class="filter box " data-filterkey="Pret">
								<div class="title-h">
									<p class="title">
										Pret
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__labelprice-0-50">
														<div class="new-checkbox fl"><input id="__labelprice-0-50" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p0-50?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p0-50" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p0-50?_crawl=0" class="-g-filter-label" data-filtervalue="p0-50">Sub 50 Lei</a>
																													<span>(106)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelprice-50-100">
														<div class="new-checkbox fl"><input id="__labelprice-50-100" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p50-100?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p50-100" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p50-100?_crawl=0" class="-g-filter-label" data-filtervalue="p50-100">50 Lei - 100 Lei</a>
																													<span>(74)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelprice-100-150">
														<div class="new-checkbox fl"><input id="__labelprice-100-150" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p100-150?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p100-150" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p100-150?_crawl=0" class="-g-filter-label" data-filtervalue="p100-150">100 Lei - 150 Lei</a>
																													<span>(40)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelprice-150-200">
														<div class="new-checkbox fl"><input id="__labelprice-150-200" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p150-200?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p150-200" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p150-200?_crawl=0" class="-g-filter-label" data-filtervalue="p150-200">150 Lei - 200 Lei</a>
																													<span>(42)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelprice-200-250">
														<div class="new-checkbox fl"><input id="__labelprice-200-250" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p200-250?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p200-250" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p200-250?_crawl=0" class="-g-filter-label" data-filtervalue="p200-250">200 Lei - 250 Lei</a>
																													<span>(37)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelprice-250-300">
														<div class="new-checkbox fl"><input id="__labelprice-250-300" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p250-300?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p250-300" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p250-300?_crawl=0" class="-g-filter-label" data-filtervalue="p250-300">250 Lei - 300 Lei</a>
																													<span>(19)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelprice-300-400">
														<div class="new-checkbox fl"><input id="__labelprice-300-400" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p300-400?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p300-400" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p300-400?_crawl=0" class="-g-filter-label" data-filtervalue="p300-400">300 Lei - 400 Lei</a>
																													<span>(31)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelprice-400-500">
														<div class="new-checkbox fl"><input id="__labelprice-400-500" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p400-500?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p400-500" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p400-500?_crawl=0" class="-g-filter-label" data-filtervalue="p400-500">400 Lei - 500 Lei</a>
																													<span>(13)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelprice-500-750">
														<div class="new-checkbox fl"><input id="__labelprice-500-750" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p500-750?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p500-750" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p500-750?_crawl=0" class="-g-filter-label" data-filtervalue="p500-750">500 Lei - 750 Lei</a>
																													<span>(2)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Producatori">
								<div class="title-h">
									<p class="title">
										Producatori
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__labelbrand-41">
														<div class="new-checkbox fl"><input id="__labelbrand-41" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/hrana-uscata-pentru-animale-acana?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="hrana-uscata-pentru-animale-acana" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/hrana-uscata-pentru-animale-acana?_crawl=0" class="-g-filter-label" data-filtervalue="hrana-uscata-pentru-animale-acana">Acana</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelbrand-1">
														<div class="new-checkbox fl"><input id="__labelbrand-1" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/advance?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="advance" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/advance?_crawl=0" class="-g-filter-label" data-filtervalue="advance">Advance</a>
																													<span>(12)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelbrand-251">
														<div class="new-checkbox fl"><input id="__labelbrand-251" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/amity?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="amity" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/amity?_crawl=0" class="-g-filter-label" data-filtervalue="amity">Amity</a>
																													<span>(12)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelbrand-75">
														<div class="new-checkbox fl"><input id="__labelbrand-75" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/applaws?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="applaws" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/applaws?_crawl=0" class="-g-filter-label" data-filtervalue="applaws">Applaws</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelbrand-213">
														<div class="new-checkbox fl"><input id="__labelbrand-213" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/biopet-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="biopet-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/biopet-5?_crawl=0" class="-g-filter-label" data-filtervalue="biopet-5">BioPet</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-215">
														<div class="new-checkbox fl"><input id="__labelbrand-215" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/bonacibo?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="bonacibo" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/bonacibo?_crawl=0" class="-g-filter-label" data-filtervalue="bonacibo">BonaCibo</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-252">
														<div class="new-checkbox fl"><input id="__labelbrand-252" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/bravery?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="bravery" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/bravery?_crawl=0" class="-g-filter-label" data-filtervalue="bravery">Bravery</a>
																													<span>(13)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-142">
														<div class="new-checkbox fl"><input id="__labelbrand-142" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/brit?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="brit" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/brit?_crawl=0" class="-g-filter-label" data-filtervalue="brit">Brit</a>
																													<span>(24)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-125">
														<div class="new-checkbox fl"><input id="__labelbrand-125" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/bungener?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="bungener" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/bungener?_crawl=0" class="-g-filter-label" data-filtervalue="bungener">Bungener</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-146">
														<div class="new-checkbox fl"><input id="__labelbrand-146" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/carnilove?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="carnilove" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/carnilove?_crawl=0" class="-g-filter-label" data-filtervalue="carnilove">Carnilove</a>
																													<span>(22)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-186">
														<div class="new-checkbox fl"><input id="__labelbrand-186" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/cherie?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="cherie" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/cherie?_crawl=0" class="-g-filter-label" data-filtervalue="cherie">Cherie</a>
																													<span>(8)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-28">
														<div class="new-checkbox fl"><input id="__labelbrand-28" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/dolina?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="dolina" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/dolina?_crawl=0" class="-g-filter-label" data-filtervalue="dolina">Dolina</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-43">
														<div class="new-checkbox fl"><input id="__labelbrand-43" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/equilibrio?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="equilibrio" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/equilibrio?_crawl=0" class="-g-filter-label" data-filtervalue="equilibrio">Equilibrio</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-52">
														<div class="new-checkbox fl"><input id="__labelbrand-52" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/hill-s?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="hill-s" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/hill-s?_crawl=0" class="-g-filter-label" data-filtervalue="hill-s">Hill's</a>
																													<span>(41)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-204">
														<div class="new-checkbox fl"><input id="__labelbrand-204" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/hill-s-pet-nutrition?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="hill-s-pet-nutrition" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/hill-s-pet-nutrition?_crawl=0" class="-g-filter-label" data-filtervalue="hill-s-pet-nutrition">Hill's Pet Nutrition</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-231">
														<div class="new-checkbox fl"><input id="__labelbrand-231" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/kittix?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="kittix" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/kittix?_crawl=0" class="-g-filter-label" data-filtervalue="kittix">Kittix</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-161">
														<div class="new-checkbox fl"><input id="__labelbrand-161" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/libra?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="libra" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/libra?_crawl=0" class="-g-filter-label" data-filtervalue="libra">Libra</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-153">
														<div class="new-checkbox fl"><input id="__labelbrand-153" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/lolopets?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="lolopets" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/lolopets?_crawl=0" class="-g-filter-label" data-filtervalue="lolopets">LoloPets</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-157">
														<div class="new-checkbox fl"><input id="__labelbrand-157" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/matisse?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="matisse" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/matisse?_crawl=0" class="-g-filter-label" data-filtervalue="matisse">Matisse</a>
																													<span>(12)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-258">
														<div class="new-checkbox fl"><input id="__labelbrand-258" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/nashiday?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="nashiday" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/nashiday?_crawl=0" class="-g-filter-label" data-filtervalue="nashiday">NashiDay</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-250">
														<div class="new-checkbox fl"><input id="__labelbrand-250" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/nutribest?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="nutribest" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/nutribest?_crawl=0" class="-g-filter-label" data-filtervalue="nutribest">Nutribest</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-42">
														<div class="new-checkbox fl"><input id="__labelbrand-42" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/orijen?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="orijen" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/orijen?_crawl=0" class="-g-filter-label" data-filtervalue="orijen">Orijen</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-2">
														<div class="new-checkbox fl"><input id="__labelbrand-2" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pro-plan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pro-plan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pro-plan?_crawl=0" class="-g-filter-label" data-filtervalue="pro-plan">PRO PLAN</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-5">
														<div class="new-checkbox fl"><input id="__labelbrand-5" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/purina?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="purina" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/purina?_crawl=0" class="-g-filter-label" data-filtervalue="purina">PURINA</a>
																													<span>(24)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-107">
														<div class="new-checkbox fl"><input id="__labelbrand-107" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/reflex?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="reflex" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/reflex?_crawl=0" class="-g-filter-label" data-filtervalue="reflex">Reflex</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-8">
														<div class="new-checkbox fl"><input id="__labelbrand-8" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/romvac?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="romvac" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/romvac?_crawl=0" class="-g-filter-label" data-filtervalue="romvac">Romvac</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-3">
														<div class="new-checkbox fl"><input id="__labelbrand-3" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/royal-canin?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="royal-canin" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin?_crawl=0" class="-g-filter-label" data-filtervalue="royal-canin">Royal Canin</a>
																													<span>(95)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-49">
														<div class="new-checkbox fl"><input id="__labelbrand-49" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/taste-of-the-wild?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="taste-of-the-wild" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/taste-of-the-wild?_crawl=0" class="-g-filter-label" data-filtervalue="taste-of-the-wild">Taste of the Wild</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-131">
														<div class="new-checkbox fl"><input id="__labelbrand-131" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/tropicat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="tropicat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/tropicat?_crawl=0" class="-g-filter-label" data-filtervalue="tropicat">Tropicat</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-183">
														<div class="new-checkbox fl"><input id="__labelbrand-183" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/unica-classe-183?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="unica-classe-183" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/unica-classe-183?_crawl=0" class="-g-filter-label" data-filtervalue="unica-classe-183">Unica Classe</a>
																													<span>(10)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-11">
														<div class="new-checkbox fl"><input id="__labelbrand-11" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vet-expert?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vet-expert" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vet-expert?_crawl=0" class="-g-filter-label" data-filtervalue="vet-expert">VET EXPERT</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-64">
														<div class="new-checkbox fl"><input id="__labelbrand-64" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vetriscience?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vetriscience" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vetriscience?_crawl=0" class="-g-filter-label" data-filtervalue="vetriscience">VetriScience</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-83">
														<div class="new-checkbox fl"><input id="__labelbrand-83" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vitakraft?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vitakraft" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vitakraft?_crawl=0" class="-g-filter-label" data-filtervalue="vitakraft">VitaKraft</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-260">
														<div class="new-checkbox fl"><input id="__labelbrand-260" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/zaza?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="zaza" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/zaza?_crawl=0" class="-g-filter-label" data-filtervalue="zaza">Zaza</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-259">
														<div class="new-checkbox fl"><input id="__labelbrand-259" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/zuzicat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="zuzicat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/zuzicat?_crawl=0" class="-g-filter-label" data-filtervalue="zuzicat">ZuziCat</a>
																													<span>(4)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Rating">
								<div class="title-h">
									<p class="title">
										Rating
									</p>
								</div>

																	<ul class="option-group option-imageAndText-group ">
										 																							<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r4-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r4-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r4-5?_crawl=0" class="-g-filter-label" data-filtervalue="r4-5">Peste
															<div class="rating">
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(54)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r3-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r3-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r3-5?_crawl=0" class="-g-filter-label" data-filtervalue="r3-5">Peste
															<div class="rating">
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(55)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r2-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r2-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r2-5?_crawl=0" class="-g-filter-label" data-filtervalue="r2-5">Peste
															<div class="rating">
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(55)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r1-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r1-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r1-5?_crawl=0" class="-g-filter-label" data-filtervalue="r1-5">Peste
															<div class="rating">
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(55)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r0-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r0-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r0-5?_crawl=0" class="-g-filter-label" data-filtervalue="r0-5">Peste
															<div class="rating">
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(364)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter " data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Cantitate">
								<div class="title-h">
									<p class="title">
										Cantitate
									</p>
								</div>

																	<ul class="option-group option-imageAndText-group  ">
										 																							<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/10-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="10-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/10-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="10-kg-2">
																														10 kg
														</a>
																													<span>(56)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="1-5-kg-2">
																														1.5 kg
														</a>
																													<span>(53)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/2-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="2-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/2-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="2-kg-2">
																														2 kg
														</a>
																													<span>(52)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/400-g-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="400-g-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/400-g-2?_crawl=0" class="-g-filter-label" data-filtervalue="400-g-2">
																														400 g
														</a>
																													<span>(30)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/15-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="15-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/15-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="15-kg-2">
																														15 kg
														</a>
																													<span>(20)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/3-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="3-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/3-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="3-kg-2">
																														3 kg
														</a>
																													<span>(19)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/7-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="7-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/7-kg?_crawl=0" class="-g-filter-label" data-filtervalue="7-kg">
																														7 kg
														</a>
																													<span>(14)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/4-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="4-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/4-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="4-kg-2">
																														4 kg
														</a>
																													<span>(11)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/6-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="6-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/6-kg?_crawl=0" class="-g-filter-label" data-filtervalue="6-kg">
																														6 kg
														</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/300-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="300-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/300-g?_crawl=0" class="-g-filter-label" data-filtervalue="300-g">
																														300 G
														</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/8-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="8-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/8-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="8-kg-2">
																														8 kg
														</a>
																													<span>(8)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1x80-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1x80-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1x80-g?_crawl=0" class="-g-filter-label" data-filtervalue="1x80-g">
																														1x80 g
														</a>
																													<span>(8)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/12-x-85-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="12-x-85-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/12-x-85-g?_crawl=0" class="-g-filter-label" data-filtervalue="12-x-85-g">
																														12 x 85 g
														</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-x-85-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-x-85-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-x-85-g?_crawl=0" class="-g-filter-label" data-filtervalue="1-x-85-g">
																														1 x 85 g
														</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-3?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5-kg-3" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-3?_crawl=0" class="-g-filter-label" data-filtervalue="1-5-kg-3">
																														1,5 kg
														</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/12-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="12-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/12-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="12-kg-2">
																														12 kg
														</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/85-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="85-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/85-g?_crawl=0" class="-g-filter-label" data-filtervalue="85-g">
																														85 g
														</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/800-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="800-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/800-g?_crawl=0" class="-g-filter-label" data-filtervalue="800-g">
																														800 G
														</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/7-5-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="7-5-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/7-5-kg?_crawl=0" class="-g-filter-label" data-filtervalue="7-5-kg">
																														7.5 kg
														</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-kg-4?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-kg-4" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-kg-4?_crawl=0" class="-g-filter-label" data-filtervalue="1-kg-4">
																														1 kg
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/10-2-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="10-2-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/10-2-kg?_crawl=0" class="-g-filter-label" data-filtervalue="10-2-kg">
																														10+2 kg
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-8-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-8-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-8-kg?_crawl=0" class="-g-filter-label" data-filtervalue="1-8-kg">
																														1.8 kg
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/350-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="350-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/350-g?_crawl=0" class="-g-filter-label" data-filtervalue="350-g">
																														350 g
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/6-6-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="6-6-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/6-6-kg?_crawl=0" class="-g-filter-label" data-filtervalue="6-6-kg">
																														6.6 kg
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/4-5-kg-4?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="4-5-kg-4" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/4-5-kg-4?_crawl=0" class="-g-filter-label" data-filtervalue="4-5-kg-4">
																														4,5 kg
														</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/100-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="100-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/100-g?_crawl=0" class="-g-filter-label" data-filtervalue="100-g">
																														100 g
														</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/5-4-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="5-4-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/5-4-kg?_crawl=0" class="-g-filter-label" data-filtervalue="5-4-kg">
																														5,4 kg
														</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/3-5-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="3-5-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/3-5-kg?_crawl=0" class="-g-filter-label" data-filtervalue="3-5-kg">
																														3.5 kg
														</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/10kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="10kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/10kg?_crawl=0" class="-g-filter-label" data-filtervalue="10kg">
																														10kg
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/8-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="8-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/8-g?_crawl=0" class="-g-filter-label" data-filtervalue="8-g">
																														8 g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/2-5-kg-3?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="2-5-kg-3" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/2-5-kg-3?_crawl=0" class="-g-filter-label" data-filtervalue="2-5-kg-3">
																														2.5 kg
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5-g?_crawl=0" class="-g-filter-label" data-filtervalue="1-5-g">
																														1.5 g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1x156-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1x156-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1x156-g?_crawl=0" class="-g-filter-label" data-filtervalue="1x156-g">
																														1x156 g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5?_crawl=0" class="-g-filter-label" data-filtervalue="1-5">
																														1.5
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-4?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5-kg-4" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-4?_crawl=0" class="-g-filter-label" data-filtervalue="1-5-kg-4">
																														1.5  kg
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/80-bucati-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="80-bucati-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/80-bucati-2?_crawl=0" class="-g-filter-label" data-filtervalue="80-bucati-2">
																														80 Bucati
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/30-comprimate?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="30-comprimate" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/30-comprimate?_crawl=0" class="-g-filter-label" data-filtervalue="30-comprimate">
																														30 comprimate
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/180-tablete?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="180-tablete" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/180-tablete?_crawl=0" class="-g-filter-label" data-filtervalue="180-tablete">
																														180 Tablete
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/3-buc?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="3-buc" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/3-buc?_crawl=0" class="-g-filter-label" data-filtervalue="3-buc">
																														3 buc
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/300g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="300g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/300g?_crawl=0" class="-g-filter-label" data-filtervalue="300g">
																														300g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/5-ml?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="5-ml" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/5-ml?_crawl=0" class="-g-filter-label" data-filtervalue="5-ml">
																														5 ml
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-2-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-2-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-2-kg?_crawl=0" class="-g-filter-label" data-filtervalue="1-2-kg">
																														1.2 kg
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/750-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="750-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/750-g?_crawl=0" class="-g-filter-label" data-filtervalue="750-g">
																														750 g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Actiune">
								<div class="title-h">
									<p class="title">
										Actiune
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__label118">
														<div class="new-checkbox fl"><input id="__label118" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/capuse?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="capuse" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/capuse?_crawl=0" class="-g-filter-label" data-filtervalue="capuse">Capuse</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label119">
														<div class="new-checkbox fl"><input id="__label119" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pureci?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pureci" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pureci?_crawl=0" class="-g-filter-label" data-filtervalue="pureci">Pureci</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label120">
														<div class="new-checkbox fl"><input id="__label120" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/paduchi?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="paduchi" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/paduchi?_crawl=0" class="-g-filter-label" data-filtervalue="paduchi">paduchi</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label150">
														<div class="new-checkbox fl"><input id="__label150" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/articulatii?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="articulatii" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/articulatii?_crawl=0" class="-g-filter-label" data-filtervalue="articulatii">Articulatii</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label154">
														<div class="new-checkbox fl"><input id="__label154" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/piele-si-blana?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="piele-si-blana" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/piele-si-blana?_crawl=0" class="-g-filter-label" data-filtervalue="piele-si-blana">Piele si blana</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label161">
														<div class="new-checkbox fl"><input id="__label161" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/controlul-greutatii?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="controlul-greutatii" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/controlul-greutatii?_crawl=0" class="-g-filter-label" data-filtervalue="controlul-greutatii">Controlul greutatii</a>
																													<span>(13)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label194">
														<div class="new-checkbox fl"><input id="__label194" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/digestie?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="digestie" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/digestie?_crawl=0" class="-g-filter-label" data-filtervalue="digestie">Digestie</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label256">
														<div class="new-checkbox fl"><input id="__label256" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/sistem-digestiv?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="sistem-digestiv" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/sistem-digestiv?_crawl=0" class="-g-filter-label" data-filtervalue="sistem-digestiv">Sistem Digestiv</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label387">
														<div class="new-checkbox fl"><input id="__label387" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/afectiuni-digestive?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="afectiuni-digestive" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/afectiuni-digestive?_crawl=0" class="-g-filter-label" data-filtervalue="afectiuni-digestive">Afectiuni Digestive</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label392">
														<div class="new-checkbox fl"><input id="__label392" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/probleme-urinare?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="probleme-urinare" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/probleme-urinare?_crawl=0" class="-g-filter-label" data-filtervalue="probleme-urinare">Probleme urinare</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label659">
														<div class="new-checkbox fl"><input id="__label659" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ajuta-la-o-digestie-buna?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ajuta-la-o-digestie-buna" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ajuta-la-o-digestie-buna?_crawl=0" class="-g-filter-label" data-filtervalue="ajuta-la-o-digestie-buna">Ajuta la o digestie buna</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label701">
														<div class="new-checkbox fl"><input id="__label701" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/eliminare-ghemuri?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="eliminare-ghemuri" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/eliminare-ghemuri?_crawl=0" class="-g-filter-label" data-filtervalue="eliminare-ghemuri">Eliminare ghemuri</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label867">
														<div class="new-checkbox fl"><input id="__label867" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pisici-castrate?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pisici-castrate" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pisici-castrate?_crawl=0" class="-g-filter-label" data-filtervalue="pisici-castrate">Pisici castrate</a>
																													<span>(2)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Aroma">
								<div class="title-h">
									<p class="title">
										Aroma
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__label38">
														<div class="new-checkbox fl"><input id="__label38" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui?_crawl=0" class="-g-filter-label" data-filtervalue="pui">Pui</a>
																													<span>(50)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label92">
														<div class="new-checkbox fl"><input id="__label92" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/proteina-animala?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="proteina-animala" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/proteina-animala?_crawl=0" class="-g-filter-label" data-filtervalue="proteina-animala">Proteina Animala</a>
																													<span>(34)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label45">
														<div class="new-checkbox fl"><input id="__label45" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/somon?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="somon" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/somon?_crawl=0" class="-g-filter-label" data-filtervalue="somon">Somon</a>
																													<span>(19)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label43">
														<div class="new-checkbox fl"><input id="__label43" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/curcan?_crawl=0" class="-g-filter-label" data-filtervalue="curcan">Curcan</a>
																													<span>(7)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label41">
														<div class="new-checkbox fl"><input id="__label41" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/rata?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="rata" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/rata?_crawl=0" class="-g-filter-label" data-filtervalue="rata">Rata</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label180">
														<div class="new-checkbox fl"><input id="__label180" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-peste-oua?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-peste-oua" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-peste-oua?_crawl=0" class="-g-filter-label" data-filtervalue="pui-peste-oua">Pui, peste, oua</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label174">
														<div class="new-checkbox fl"><input id="__label174" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-curcan?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-curcan">Pui si curcan</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label685">
														<div class="new-checkbox fl"><input id="__label685" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton-si-somon?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton-si-somon" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton-si-somon?_crawl=0" class="-g-filter-label" data-filtervalue="ton-si-somon">Ton si somon</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label39">
														<div class="new-checkbox fl"><input id="__label39" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/peste?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="peste" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/peste?_crawl=0" class="-g-filter-label" data-filtervalue="peste">Peste</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label210">
														<div class="new-checkbox fl"><input id="__label210" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-orez?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-orez" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-orez?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-orez">Pui si Orez</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label40">
														<div class="new-checkbox fl"><input id="__label40" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/miel?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="miel" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/miel?_crawl=0" class="-g-filter-label" data-filtervalue="miel">Miel</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label2099">
														<div class="new-checkbox fl"><input id="__label2099" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/crap-si-pastrav?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="crap-si-pastrav" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/crap-si-pastrav?_crawl=0" class="-g-filter-label" data-filtervalue="crap-si-pastrav">Crap si pastrav</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1163">
														<div class="new-checkbox fl"><input id="__label1163" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/rata-si-curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="rata-si-curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/rata-si-curcan?_crawl=0" class="-g-filter-label" data-filtervalue="rata-si-curcan">Rata si curcan</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label373">
														<div class="new-checkbox fl"><input id="__label373" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-iepure?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-iepure" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-iepure?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-iepure">Pui si iepure</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1421">
														<div class="new-checkbox fl"><input id="__label1421" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/miel-si-mistret?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="miel-si-mistret" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/miel-si-mistret?_crawl=0" class="-g-filter-label" data-filtervalue="miel-si-mistret">Miel si mistret</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1164">
														<div class="new-checkbox fl"><input id="__label1164" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/somon-si-curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="somon-si-curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/somon-si-curcan?_crawl=0" class="-g-filter-label" data-filtervalue="somon-si-curcan">Somon si curcan</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label823">
														<div class="new-checkbox fl"><input id="__label823" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pastrav-si-somon-afumat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pastrav-si-somon-afumat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pastrav-si-somon-afumat?_crawl=0" class="-g-filter-label" data-filtervalue="pastrav-si-somon-afumat">Pastrav si somon afumat</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label46">
														<div class="new-checkbox fl"><input id="__label46" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton?_crawl=0" class="-g-filter-label" data-filtervalue="ton">Ton</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label47">
														<div class="new-checkbox fl"><input id="__label47" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vita?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vita" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vita?_crawl=0" class="-g-filter-label" data-filtervalue="vita">Vita</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label824">
														<div class="new-checkbox fl"><input id="__label824" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/prepelita-si-rata?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="prepelita-si-rata" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/prepelita-si-rata?_crawl=0" class="-g-filter-label" data-filtervalue="prepelita-si-rata">Prepelita si rata</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label822">
														<div class="new-checkbox fl"><input id="__label822" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vanat-si-somon-afumat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vanat-si-somon-afumat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vanat-si-somon-afumat?_crawl=0" class="-g-filter-label" data-filtervalue="vanat-si-somon-afumat">vanat si somon afumat</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1280">
														<div class="new-checkbox fl"><input id="__label1280" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/somon-si-ton?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="somon-si-ton" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/somon-si-ton?_crawl=0" class="-g-filter-label" data-filtervalue="somon-si-ton">Somon si ton</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1305">
														<div class="new-checkbox fl"><input id="__label1305" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/curcan-si-pui?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="curcan-si-pui" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/curcan-si-pui?_crawl=0" class="-g-filter-label" data-filtervalue="curcan-si-pui">Curcan si pui</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label211">
														<div class="new-checkbox fl"><input id="__label211" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/miel-si-orez?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="miel-si-orez" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/miel-si-orez?_crawl=0" class="-g-filter-label" data-filtervalue="miel-si-orez">Miel si Orez</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label2093">
														<div class="new-checkbox fl"><input id="__label2093" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/mix?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="mix" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/mix?_crawl=0" class="-g-filter-label" data-filtervalue="mix">Mix</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1422">
														<div class="new-checkbox fl"><input id="__label1422" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ren?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ren" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ren?_crawl=0" class="-g-filter-label" data-filtervalue="ren">Ren</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label415">
														<div class="new-checkbox fl"><input id="__label415" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-curcan?_crawl=0" class="-g-filter-label" data-filtervalue="pui-curcan">Pui, Curcan</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1402">
														<div class="new-checkbox fl"><input id="__label1402" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton-cu-fasole-verde?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton-cu-fasole-verde" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton-cu-fasole-verde?_crawl=0" class="-g-filter-label" data-filtervalue="ton-cu-fasole-verde">Ton cu fasole verde</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1401">
														<div class="new-checkbox fl"><input id="__label1401" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-cu-spanac?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-cu-spanac" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-cu-spanac?_crawl=0" class="-g-filter-label" data-filtervalue="pui-cu-spanac">Pui cu spanac</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1400">
														<div class="new-checkbox fl"><input id="__label1400" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-in-sos-de-dovleac?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-in-sos-de-dovleac" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-in-sos-de-dovleac?_crawl=0" class="-g-filter-label" data-filtervalue="pui-in-sos-de-dovleac">Pui in sos de dovleac</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1399">
														<div class="new-checkbox fl"><input id="__label1399" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton-si-morcovi?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton-si-morcovi" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton-si-morcovi?_crawl=0" class="-g-filter-label" data-filtervalue="ton-si-morcovi">Ton si Morcovi</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1206">
														<div class="new-checkbox fl"><input id="__label1206" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/piept-de-pui?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="piept-de-pui" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/piept-de-pui?_crawl=0" class="-g-filter-label" data-filtervalue="piept-de-pui">piept de pui</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label480">
														<div class="new-checkbox fl"><input id="__label480" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton-si-creveti?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton-si-creveti" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton-si-creveti?_crawl=0" class="-g-filter-label" data-filtervalue="ton-si-creveti">Ton si Creveti</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label788">
														<div class="new-checkbox fl"><input id="__label788" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-ficat-in-sos?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-ficat-in-sos" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-ficat-in-sos?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-ficat-in-sos">Pui si ficat in sos</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1140">
														<div class="new-checkbox fl"><input id="__label1140" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-branza?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-branza" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-branza?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-branza">Pui si Branza</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label873">
														<div class="new-checkbox fl"><input id="__label873" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/iepure-si-rata?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="iepure-si-rata" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/iepure-si-rata?_crawl=0" class="-g-filter-label" data-filtervalue="iepure-si-rata">Iepure si rata</a>
																													<span>(1)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Varsta">
								<div class="title-h">
									<p class="title">
										Varsta
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__label36">
														<div class="new-checkbox fl"><input id="__label36" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/adult?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="adult" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/adult?_crawl=0" class="-g-filter-label" data-filtervalue="adult">Adult</a>
																													<span>(166)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label98">
														<div class="new-checkbox fl"><input id="__label98" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/adult-senior?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="adult-senior" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/adult-senior?_crawl=0" class="-g-filter-label" data-filtervalue="adult-senior">Adult, Senior</a>
																													<span>(63)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label59">
														<div class="new-checkbox fl"><input id="__label59" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/junior-kitten?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="junior-kitten" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/junior-kitten?_crawl=0" class="-g-filter-label" data-filtervalue="junior-kitten">Junior (Kitten)</a>
																													<span>(26)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label302">
														<div class="new-checkbox fl"><input id="__label302" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/toate-varstele?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="toate-varstele" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/toate-varstele?_crawl=0" class="-g-filter-label" data-filtervalue="toate-varstele">Toate varstele</a>
																													<span>(17)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label1236">
														<div class="new-checkbox fl"><input id="__label1236" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/kitten?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="kitten" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/kitten?_crawl=0" class="-g-filter-label" data-filtervalue="kitten">Kitten</a>
																													<span>(10)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label35">
														<div class="new-checkbox fl"><input id="__label35" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/junior?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="junior" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/junior?_crawl=0" class="-g-filter-label" data-filtervalue="junior">Junior</a>
																													<span>(8)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label102">
														<div class="new-checkbox fl"><input id="__label102" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/junior-adult-senior?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="junior-adult-senior" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/junior-adult-senior?_crawl=0" class="-g-filter-label" data-filtervalue="junior-adult-senior">Junior, Adult, Senior</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label37">
														<div class="new-checkbox fl"><input id="__label37" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/senior?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="senior" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/senior?_crawl=0" class="-g-filter-label" data-filtervalue="senior">Senior</a>
																													<span>(5)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Tip prezentare">
								<div class="title-h">
									<p class="title">
										Tip prezentare
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__label60">
														<div class="new-checkbox fl"><input id="__label60" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/sac?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="sac" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/sac?_crawl=0" class="-g-filter-label" data-filtervalue="sac">Sac</a>
																													<span>(300)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label149">
														<div class="new-checkbox fl"><input id="__label149" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/punga?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="punga" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/punga?_crawl=0" class="-g-filter-label" data-filtervalue="punga">Punga</a>
																													<span>(27)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label93">
														<div class="new-checkbox fl"><input id="__label93" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/plic?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="plic" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/plic?_crawl=0" class="-g-filter-label" data-filtervalue="plic">Plic</a>
																													<span>(17)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label107">
														<div class="new-checkbox fl"><input id="__label107" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/conserva?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="conserva" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/conserva?_crawl=0" class="-g-filter-label" data-filtervalue="conserva">Conserva</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label134">
														<div class="new-checkbox fl"><input id="__label134" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/comprimat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="comprimat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/comprimat?_crawl=0" class="-g-filter-label" data-filtervalue="comprimat">Comprimat</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label872">
														<div class="new-checkbox fl"><input id="__label872" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/baton?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="baton" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/baton?_crawl=0" class="-g-filter-label" data-filtervalue="baton">Baton</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label716">
														<div class="new-checkbox fl"><input id="__label716" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/servetele-umede?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="servetele-umede" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/servetele-umede?_crawl=0" class="-g-filter-label" data-filtervalue="servetele-umede">Servetele umede</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label237">
														<div class="new-checkbox fl"><input id="__label237" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/sticla?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="sticla" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/sticla?_crawl=0" class="-g-filter-label" data-filtervalue="sticla">Sticla</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label103">
														<div class="new-checkbox fl"><input id="__label103" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/cutie?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="cutie" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/cutie?_crawl=0" class="-g-filter-label" data-filtervalue="cutie">Cutie</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label80">
														<div class="new-checkbox fl"><input id="__label80" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/tub?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="tub" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/tub?_crawl=0" class="-g-filter-label" data-filtervalue="tub">Tub</a>
																													<span>(1)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div><div class="filter box -g-category-sidebar-categories -g-category-sidebar-leaf" data-filterkey="categories">
											<div class="title-h line">
																							 											<p class="title" data-categoryimage="">
											Hrana Uscata Pisici
										</p>
																														</div>
					
					<ul class="option-group cat ignoreMore">
																																																																																																																																																																																																																																				

																																																									<li>
												<a class="active-account" href="https://www.petmax.ro/hrana-uscata-pisici">
													Hrana Uscata Pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/hrana-umeda-pisici">
													Hrana Umeda
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/diete-veterinare-pisici">
													Diete veterinare pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/lapte-praf-pisici">
													Lapte Pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/farmacie-veterinara-pisici">
													Farmacie Pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/igiena-si-ingrijire-pisici">
													Igiena si ingrijire pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/accesorii-pisici">
													Accesorii Pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/recompense-delicioase-pisici">
													Recompense Delicioase
												</a>
												<span></span>
											</li>
																																													</ul>
				</div>
														
			
		
			
		
			
		
			
		
			
		
										<script>
			$(document).ready(function(){
				$(document).on('click', '.-g-filter-input', function(e){
					let parentElement = $(this).parents('#nav-filter');
					$.Gomag.trigger('Product/Filter/Before/Redirect', {filters: $(this).val(),parent: parentElement});
					window.location = $(this).val();
				})
				})
			</script>

			
		
				</div>
			</div><div id="wrapper">
			<!-- BLOCK:2267e6581d6ddaf7035805b824e7409c start -->
<div id="_cartSummary" class="hide"></div>

<script>
	$(document).ready(function() {

		$(document).on('keypress', '.-g-input-loader', function(){
			$(this).addClass('-g-input-loading');
		})

		$.Gomag.bind('Product/Add/To/Cart/After', function(eventResponse, properties)
		{
									var data = JSON.parse(properties.data);
			$('.q-cart').html(data.quantity);
			if(parseFloat(data.quantity) > 0)
			{
				$('.q-cart').removeClass('hide');
			}
			else
			{
				$('.q-cart').addClass('hide');
			}
			$('.cartPrice').html(data.subtotal + ' ' + data.currency);
			$('.cartProductCount').html(data.quantity);


		})
		$('#_cartSummary').on('updateCart', function(event, cart) {
			var t = $(this);

			$.get('https://www.petmax.ro/cart-update', {
				cart: cart
			}, function(data) {

				$('.q-cart').html(data.quantity);
				if(parseFloat(data.quantity) > 0)
				{
					$('.q-cart').removeClass('hide');
				}
				else
				{
					$('.q-cart').addClass('hide');
				}
				$('.cartPrice').html(data.subtotal + ' ' + data.currency);
				$('.cartProductCount').html(data.quantity);
			}, 'json');
			window.ga = window.ga || function() {
				(ga.q = ga.q || []).push(arguments)
			};
			ga('send', 'event', 'Buton', 'Click', 'Adauga_Cos');
		});

		if(window.gtag_report_conversion) {
			$(document).on("click", 'li.phone-m', function() {
				var phoneNo = $('li.phone-m').children( "a").attr('href');
				gtag_report_conversion(phoneNo);
			});

		}

	});
</script>



<header class="main-header container-bg clearfix fix-nav animate-menu" data-block="headerBlock">
	<div class="discount-tape container-h full -g-hide" id="_gomagHellobar" style="display: none;"></div>

		
	<div class="top-head-bg container-h full">

		<div class="top-head container-h">
			<div class="row">
				<div class="col-md-3 col-sm-3 col-xs-5 logo-h">
					
	<a href="https://www.petmax.ro" id="logo" data-pageid="2">
		<img src="https://gomagcdn.ro/domains/petmax.ro/files/company/logo6793.jpg" fetchpriority="high" class="img-responsive" alt="PetMax.ro" title="PetMax.ro" width="200" height="50" style="width:auto;">
	</a>
				</div>
				<div class="col-md-4 col-sm-4 col-xs-7 main search-form-box">
					
<form name="search-form" class="search-form" action="https://www.petmax.ro/produse" id="_searchFormMainHeader">

	<input id="_autocompleteSearchMainHeader" name="c" class="input-placeholder -g-input-loader" type="text" placeholder="Cauta in site..." aria-label="Search" value="" autocomplete="off">
	<button id="_doSearch" class="search-button" aria-hidden="true">
		<i class="fa fa-search" aria-hidden="true"></i>
	</button>

				<script>
			$(document).ready(function() {

				$('#_autocompleteSearchMainHeader').autocomplete({
					serviceUrl: 'https://www.petmax.ro/autocomplete',
					minChars: 2,
					deferRequestBy: 700,
					appendTo: '#_searchFormMainHeader',
					width: parseInt($('#_doSearch').offset().left) - parseInt($('#_autocompleteSearchMainHeader').offset().left),
					formatResult: function(suggestion, currentValue) {
						return suggestion.value;
					},
					onSelect: function(suggestion) {
						$(this).val(suggestion.data);
					},
					onSearchComplete: function(suggestion) {
						$(this).removeClass('-g-input-loading');
					}
				});
				$(document).on('click', '#_doSearch', function(e){
					e.preventDefault();
					if($('#_autocompleteSearchMainHeader').val() != '')
					{
						$('#_searchFormMainHeader').submit();
					}
				})
			});
		</script>
	

<div class="autocomplete-suggestions" style="position: absolute; display: none; width: 331px; max-height: 300px; z-index: 9999;"></div></form>
				</div>
				<div class="col-md-5 col-sm-5 acount-section">
					
<ul>
	<li class="search-m hide">
		<a href="#" class="-g-no-url" aria-label="Cauta in site..." data-pageid="">
			<i class="fa fa-search search-open" aria-hidden="true"></i>
			<i style="display:none" class="fa fa-times search-close" aria-hidden="true"></i>
		</a>
	</li>
	<li class="-g-user-icon">
		<a href="https://www.petmax.ro/inregistrare" aria-label="Intra in cont" data-pageid="15">
		<i class="fa fa-user-o" aria-hidden="true"></i>
		<span>Intra in cont</span>
	</a>
</li>
	
				<li class="contact-header">
			<a href="tel:0215558662" aria-label="Contacteaza-ne" data-pageid="3">
				<i class="fa fa-phone" aria-hidden="true"></i>
									<span class="count-phone">1</span>
								<span>0215558662</span>
			</a>
		</li>
				<li class="contact-header -g-contact-phone2">
			<a href="tel:0770746657" aria-label="Contacteaza-ne" data-pageid="3">
				<i class="fa fa-phone" aria-hidden="true"></i>
				<span class="count-phone">2</span>
				<span>0770746657</span>
			</a>
		</li>
		<li class="wishlist-header hide">
		<a href="https://www.petmax.ro/wishlist" aria-label="Wishlist" data-pageid="28">
			<span class="-g-wishlist-product-count -g-hide">0</span>
			<i class="fa fa-heart-o" aria-hidden="true"></i>
			<span class="">Favorite</span>
		</a>
	</li>
	<li class="cart-header-btn cart">
		<a class="cart-drop _showCartHeader" href="https://www.petmax.ro/cos-de-cumparaturi" aria-label="Cos de cumparaturi">
			<span class="q-cart">1</span>
			<i class="fa fa-shopping-bag" aria-hidden="true"></i>
			<span class="count cartPrice">21,39 Lei</span>
		</a>
					<div class="cart-dd  _cartShow cart-closed"></div>
			</li>

	</ul>

	<script>
		$(document).ready(function() {
			//Cart
							$('.cart').mouseenter(function() {
					$.Gomag.showCartSummary('div._cartShow');
				}).mouseleave(function() {
					$.Gomag.hideCartSummary('div._cartShow');
					$('div._cartShow').removeClass('cart-open');
				});
						$(document).on('click', '.dropdown-toggle', function() {
				window.location = $(this).attr('href');
			})
		})
	</script>

				</div>
			</div>
		</div>
	</div>


<div id="navigation">
	<nav id="main-menu" class="main-menu container-h full clearfix">
		<a href="#" class="menu-trg -g-no-url" title="Produse">
			<span>&nbsp;</span>
		</a>
		
<div class="container-h nav-menu-hh clearfix">

	<!-- BASE MENU -->
	<ul class="
			nav-menu base-menu container-h
			
			
		">

		

			
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/hrana-accesorii-caini" class="  " rel="  " title="Caini" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Caini</span>
						<i class="fa fa-angle-down"></i>
				</a>

									<div class="menu-dd column3 no-sub" style="left: 0px;">
										<ul class="drop-list clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-uscata-caini" class="title    " rel="  " title="Hrana Uscata Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Uscata Caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-umeda-caini" class="title    " rel="  " title="Hrana Umeda Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Umeda Caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/diete-veterinare-caini" class="title    " rel="  " title="Diete veterinare caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Diete veterinare caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/recompense-delicioase-caini" class="title    " rel="  " title="Recompense delicioase" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Recompense delicioase
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-medicamente-caini" class="title    " rel="  " title="Farmacie Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Caini
												</a>
											</p>
																																															<a href="https://www.petmax.ro/dermatologice-caini" rel="  " title="Dermatologice Caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Dermatologice Caini</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-cardio-caini" rel="  " title="Afectiuni cardio" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni cardio</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-digestive-caini" rel="  " title="Afectiuni Digestive" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Digestive</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-hepatice-caini" rel="  " title="Afectiuni Hepatice" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Hepatice</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-renale-urinare-caini" rel="  " title="Afectiuni Renale / Urinare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Renale / Urinare</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-sistem-nervos-caini" rel="  " title="Afectiuni sistem nervos" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni sistem nervos</span>
													</a>
																									<a href="https://www.petmax.ro/antibiotice-orale-caini" rel="  " title="Antibiotice Orale" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antibiotice Orale</span>
													</a>
																									<a href="https://www.petmax.ro/antiinflamatoare-caini" rel="  " title="Antiinflamatoare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antiinflamatoare</span>
													</a>
																									<a href="https://www.petmax.ro/antiparazitare-interne-externe-caini" rel="  " title="Antiparazitare interne si externe" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antiparazitare interne si externe</span>
													</a>
																									<a href="https://www.petmax.ro/articulatii-caini-suplimente" rel="  " title="Articulatii" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Articulatii</span>
													</a>
																									<a href="https://www.petmax.ro/diverse-produse-farmacie-caini" rel="  " title="Diverse caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Diverse caini</span>
													</a>
																									<a href="https://www.petmax.ro/orl-caini" rel="  " title="ORL Caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>ORL Caini</span>
													</a>
																									<a href="https://www.petmax.ro/suplimente-nutritive-vitamine-caini" rel="  " title="Suplimente nutritive, vitamine" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Suplimente nutritive, vitamine</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/lapte-praf-caini" class="title    " rel="  " title="Lapte Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Lapte Caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-economica-caini" class="title    " rel="  " title="Hrana economica caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana economica caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/accesorii-caini" class="title    " rel="  " title="Accesorii caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Accesorii caini
												</a>
											</p>
																																															<a href="https://www.petmax.ro/botnite" rel="  " title="Botnite" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Botnite</span>
													</a>
																									<a href="https://www.petmax.ro/castroane-boluri-apa-mancare-caini" rel="  " title="Castroane si boluri pentru apa si mancare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Castroane si boluri pentru apa si mancare</span>
													</a>
																									<a href="https://www.petmax.ro/custi-transport-caini" rel="  " title="Custi transport - Caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Custi transport - Caini</span>
													</a>
																									<a href="https://www.petmax.ro/hamuri-lese-si-zgarzi" rel="  " title="Hamuri, Lese si Zgarzi" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Hamuri, Lese si Zgarzi</span>
													</a>
																									<a href="https://www.petmax.ro/jucarii-caini" rel="  " title="Jucarii caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Jucarii caini</span>
													</a>
																									<a href="https://www.petmax.ro/paturi-perne-si-cosuri-pentru-caini" rel="  " title="Paturi, perne si cosuri pentru caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Paturi, perne si cosuri pentru caini</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-si-ingrijire-caini" class="title    " rel="  " title="Igiena si ingrijire caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena si ingrijire caini
												</a>
											</p>
																																															<a href="https://www.petmax.ro/sampoane-si-balsamuri-caini" rel="  " title="Sampoane si Balsamuri" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Sampoane si Balsamuri</span>
													</a>
																									<a href="https://www.petmax.ro/servetele-umede-caini" rel="  " title="Servetele Umede" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Servetele Umede</span>
													</a>
																									<a href="https://www.petmax.ro/covorase-absorbante-caini" rel="  " title="Covorase absorbante" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Covorase absorbante</span>
													</a>
																									<a href="https://www.petmax.ro/curatare-ochi-caini" rel="  " title="Curatare Ochi" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Curatare Ochi</span>
													</a>
																									<a href="https://www.petmax.ro/igiena-catel" rel="  " title="Igiena Catel" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Igiena Catel</span>
													</a>
																									<a href="https://www.petmax.ro/igiena-interior-caini" rel="  " title="Igiena Interior" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Igiena Interior</span>
													</a>
																									<a href="https://www.petmax.ro/perii-si-descalcitoare-caini" rel="  " title="Perii si descalcitoare caini" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Perii si descalcitoare caini</span>
													</a>
																									<a href="https://www.petmax.ro/solutii-atractante-caini" rel="  " title="Solutii Atractante si repelente" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Solutii Atractante si repelente</span>
													</a>
																							
										</div>
									</li>
																													</ul>
																	</div>
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/hrana-accesorii-pisici" class="  " rel="  " title="Pisici" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Pisici</span>
						<i class="fa fa-angle-down"></i>
				</a>

									<div class="menu-dd column3 no-sub" style="left: 0px;">
										<ul class="drop-list clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-uscata-pisici" class="title  -g-active-menu  " rel="  " title="Hrana Uscata Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Uscata Pisici
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-umeda-pisici" class="title    " rel="  " title="Hrana Umeda" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Umeda
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/diete-veterinare-pisici" class="title    " rel="  " title="Diete veterinare pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Diete veterinare pisici
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/lapte-praf-pisici" class="title    " rel="  " title="Lapte Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Lapte Pisici
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-veterinara-pisici" class="title    " rel="  " title="Farmacie Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Pisici
												</a>
											</p>
																																															<a href="https://www.petmax.ro/dermatologice-pisici" rel="  " title="Dermatologice Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Dermatologice Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-cardio-pisici" rel="  " title="Afectiuni Cardio" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Cardio</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-digestive-pisica" rel="  " title="Afectiuni Digestive Pisica" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Digestive Pisica</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-hepatice-pisici" rel="  " title="Afectiuni Hepatice" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Hepatice</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-renale-urinare-pisici" rel="  " title="Afectiuni Renale / Urinare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni Renale / Urinare</span>
													</a>
																									<a href="https://www.petmax.ro/afectiuni-sistem-nervos-pisici" rel="  " title="Afectiuni sistem nervos" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Afectiuni sistem nervos</span>
													</a>
																									<a href="https://www.petmax.ro/antibiotice-orale-pisici" rel="  " title="Antibiotice Orale" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antibiotice Orale</span>
													</a>
																									<a href="https://www.petmax.ro/antiinflamatoare-pisici" rel="  " title="Antiinflamatoare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antiinflamatoare</span>
													</a>
																									<a href="https://www.petmax.ro/antiparazitare-interne-externe-pisici" rel="  " title="Antiparazitare interne si externe" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Antiparazitare interne si externe</span>
													</a>
																									<a href="https://www.petmax.ro/medicamente-articulatii-pisici" rel="  " title="Articulatii" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Articulatii</span>
													</a>
																									<a href="https://www.petmax.ro/produse-farmaceutice-pisici" rel="  " title="Diverse pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Diverse pisici</span>
													</a>
																									<a href="https://www.petmax.ro/orl-pisici" rel="  " title="ORL Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>ORL Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/suplimente-nutritive-vitamine-pisici" rel="  " title="Suplimente nutritive, vitamine" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Suplimente nutritive, vitamine</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-si-ingrijire-pisici" class="title    " rel="  " title="Igiena si ingrijire pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena si ingrijire pisici
												</a>
											</p>
																																															<a href="https://www.petmax.ro/asternut-litiera-nisip-silicat" rel="  " title="Asternut litiera / Nisip / Silicat" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Asternut litiera / Nisip / Silicat</span>
													</a>
																									<a href="https://www.petmax.ro/curatare-ochi-pisici" rel="  " title="Curatare Ochi" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Curatare Ochi</span>
													</a>
																									<a href="https://www.petmax.ro/igiena-interior-pisici" rel="  " title="Igiena Interior" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Igiena Interior</span>
													</a>
																									<a href="https://www.petmax.ro/igiena-pisici" rel="  " title="Igiena Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Igiena Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/perii-si-descalcitoare-pisici" rel="  " title="Perii si descalcitoare pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Perii si descalcitoare pisici</span>
													</a>
																									<a href="https://www.petmax.ro/sampoane-si-balsamuri-pisici" rel="  " title="Sampoane si Balsamuri" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Sampoane si Balsamuri</span>
													</a>
																									<a href="https://www.petmax.ro/solutii-atractante-repelente-pisici" rel="  " title="Solutii Atractante si repelente" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Solutii Atractante si repelente</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/accesorii-pisici" class="title    " rel="  " title="Accesorii Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Accesorii Pisici
												</a>
											</p>
																																															<a href="https://www.petmax.ro/ansambluri-de-joaca-sisaluri" rel="  " title="Ansambluri de joaca, sisaluri" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Ansambluri de joaca, sisaluri</span>
													</a>
																									<a href="https://www.petmax.ro/castroane-boluri-apa-mancare-pisici" rel="  " title="Castroane si boluri pentru apa si mancare" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Castroane si boluri pentru apa si mancare</span>
													</a>
																									<a href="https://www.petmax.ro/custi-transport-pisici" rel="  " title="Custi transport - Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Custi transport - Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/jucarii-pisici" rel="  " title="Jucarii Pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Jucarii Pisici</span>
													</a>
																									<a href="https://www.petmax.ro/lese-hamuri-si-zgarzi" rel="  " title="Lese, Hamuri si Zgarzi" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Lese, Hamuri si Zgarzi</span>
													</a>
																									<a href="https://www.petmax.ro/paturi-perne-si-cosuri-pentru-pisici" rel="  " title="Paturi, perne si cosuri pentru pisici" class="    " data-gomag="" data-block-name="mainMenuD2" data-block="mainMenuD" data-pageid="">
																												<i class="fa fa-angle-right"></i>
														<span>Paturi, perne si cosuri pentru pisici</span>
													</a>
																							
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/recompense-delicioase-pisici" class="title    " rel="  " title="Recompense Delicioase" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Recompense Delicioase
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div>
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/pasari-hrana-produse" class="  " rel="  " title="Pasari" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Pasari</span>
						<i class="fa fa-angle-down"></i>
				</a>

									<div class="menu-dd column1 no-sub" style="left: 0px;">
										<ul class="drop-list clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-pasari-batoane" class="title    " rel="  " title="Hrana si Batoane Pasari" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana si Batoane Pasari
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-pasari-exotice" class="title    " rel="  " title="Farmacie Pasari Exotice" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Pasari Exotice
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div>
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/reptile" class="  " rel="  " title="Reptile" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Reptile</span>
						<i class="fa fa-angle-down"></i>
				</a>

									<div class="menu-dd column1 no-sub" style="left: 0px;">
										<ul class="drop-list clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-reptile" class="title    " rel="  " title="Farmacie reptile" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie reptile
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-reptile" class="title    " rel="  " title="Hrana Reptile" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Reptile
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-reptile" class="title    " rel="  " title="Igiena Reptile" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena Reptile
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div>
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/rozatoare" class="  " rel="  " title="Rozatoare" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Rozatoare</span>
						<i class="fa fa-angle-down"></i>
				</a>

									<div class="menu-dd column1 no-sub" style="left: 0px;">
										<ul class="drop-list clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-rozatoare" class="title    " rel="  " title="Hrana Rozatoare" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Rozatoare
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-rozatoare" class="title    " rel="  " title="Farmacie rozatoare" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie rozatoare
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div>
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/pesti-hrana-accesorii" class="  " rel="  " title="Pesti" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Pesti</span>
						<i class="fa fa-angle-down"></i>
				</a>

									<div class="menu-dd column1 no-sub" style="left: 0px;">
										<ul class="drop-list clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-pesti" class="title    " rel="  " title="Farmacie Pesti" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Pesti
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/hrana-pesti" class="title    " rel="  " title="Hrana Pesti" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Hrana Pesti
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-pesti" class="title    " rel="  " title="Igiena Pesti" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena Pesti
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div>
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/produse-veterinare-animale-ferma" class="  " rel="  " title="Animale ferma" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Animale ferma</span>
						<i class="fa fa-angle-down"></i>
				</a>

									<div class="menu-dd column1 no-sub" style="left: 0px;">
										<ul class="drop-list clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/echipamente-protectie-ferma" class="title    " rel="  " title="Echipamente protectie ferma" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Echipamente protectie ferma
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-bovine" class="title    " rel="  " title="Farmacie Bovine" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Bovine
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-cai" class="title    " rel="  " title="Farmacie cai" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie cai
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-ovine" class="title    " rel="  " title="Farmacie Ovine" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Ovine
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-pasari" class="title    " rel="  " title="Farmacie pasari" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie pasari
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/farmacie-suine" class="title    " rel="  " title="Farmacie Suine" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Farmacie Suine
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/igiena-adaposturi" class="title    " rel="  " title="Igiena Adaposturi" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Igiena Adaposturi
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/ingrijire-cai" class="title    " rel="  " title="Ingrijire cai" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Ingrijire cai
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div>
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/produse-fitosanitare" class="  " rel="  " title="Fitosanitare" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Fitosanitare</span>
						<i class="fa fa-angle-down"></i>
				</a>

									<div class="menu-dd column1 no-sub" style="left: 0px;">
										<ul class="drop-list clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/combatere-daunatori" class="title    " rel="  " title="Combatere daunatori" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Combatere daunatori
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/combatere-muste" class="title    " rel="  " title="Combatere muste" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Combatere muste
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/combatere-soareci" class="title    " rel="  " title="Combatere Soareci" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Combatere Soareci
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/insecticid-gandaci" class="title    " rel="  " title="Insecticid Gandaci" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Insecticid Gandaci
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div>
									
		</li>
		
		<li class="menu-drop __GomagMM ">
							<a href="https://www.petmax.ro/promotii-hrana-farmacie-animale" class="  " rel="  " title="Promotii" data-gomag="" data-block-name="mainMenuD0" data-pageid="80" data-block="mainMenuD">
											<span class="list">Promotii</span>
						<i class="fa fa-angle-down"></i>
				</a>

									<div class="menu-dd column1 no-sub" style="left: 0px;">
										<ul class="drop-list clearfix w100">
																																						<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/promotii-hrana-farmacie-caini" class="title    " rel="  " title="Caini" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Caini
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/promotii-hrana-farmacie-pisici" class="title    " rel="  " title="Pisici" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Pisici
												</a>
											</p>
																						
										</div>
									</li>
																																<li class="fl">
										<div class="col">
											<p class="title">
												<a href="https://www.petmax.ro/super-reduceri" class="title    " rel="  " title="Super Reduceri" data-gomag="" data-block-name="mainMenuD1" data-block="mainMenuD" data-pageid="80">
																										Super Reduceri
												</a>
											</p>
																						
										</div>
									</li>
																													</ul>
																	</div>
									
		</li>
						
		

	
		<li class="menu-drop __GomagSM   ">

			<a href="https://www.petmax.ro/blog" rel="  " title="Blog" data-gomag="" data-block="mainMenuD" data-pageid="89" class=" ">
								Blog
							</a>
					</li>
	
		
	</ul> <!-- end of BASE MENU -->

</div>		<ul class="mobile-icon fr">

							<li class="phone-m">
					<a href="tel:0215558662" title="Contacteaza-ne">
													<span class="count-phone">1</span>
												<i class="fa fa-phone" aria-hidden="true"></i>
					</a>
				</li>
										<li class="phone-m -g-contact-phone2">
					<a href="tel:0770746657" title="Contacteaza-ne">
						<span class="count-phone">2</span>
						<i class="fa fa-phone" aria-hidden="true"></i>
					</a>
				</li>
						<li class="user-m -g-user-icon">
		<a href="https://www.petmax.ro/inregistrare" aria-label="Intra in cont" data-pageid="15">
		<i class="fa fa-user-o" aria-hidden="true"></i>
		<span>Intra in cont</span>
	</a>
</li>
			<li class="wishlist-header-m hide">
				<a href="https://www.petmax.ro/wishlist">
					<span class="-g-wishlist-product-count -g-hide">0</span>
					<i class="fa fa-heart-o" aria-hidden="true"></i>

				</a>
			</li>
			<li class="cart-m">
				<a href="https://www.petmax.ro/cos-de-cumparaturi">
					<span class="q-cart">1</span>
					<i class="fa fa-shopping-bag" aria-hidden="true"></i>
				</a>
			</li>
			<li class="search-m">
				<a href="#" class="-g-no-url" aria-label="Cauta in site...">
					<i class="fa fa-search search-open" aria-hidden="true"></i>
					<i style="display:none" class="fa fa-times search-close" aria-hidden="true"></i>
				</a>
			</li>
					</ul>
	</nav>
	<!-- end main-nav -->

	<div style="display:none" class="search-form-box search-toggle">
		<form name="search-form" class="search-form" action="https://www.petmax.ro/produse" id="_searchFormMobileToggle">
			<input id="_autocompleteSearchMobileToggle" name="c" class="input-placeholder -g-input-loader" type="text" autofocus="autofocus" value="" placeholder="Cauta in site..." aria-label="Search" autocomplete="off">
			<button id="_doSearchMobile" class="search-button" aria-hidden="true">
				<i class="fa fa-search" aria-hidden="true"></i>
			</button>

										<script>
					$(document).ready(function() {
						$('#_autocompleteSearchMobileToggle').autocomplete({
							serviceUrl: 'https://www.petmax.ro/autocomplete',
							minChars: 2,
							deferRequestBy: 700,
							appendTo: '#_searchFormMobileToggle',
							width: parseInt($('#_doSearchMobile').offset().left) - parseInt($('#_autocompleteSearchMobileToggle').offset().left),
							formatResult: function(suggestion, currentValue) {
								return suggestion.value;
							},
							onSelect: function(suggestion) {
								$(this).val(suggestion.data);
							},
							onSearchComplete: function(suggestion) {
								$(this).removeClass('-g-input-loading');
							}
						});

						$(document).on('click', '#_doSearchMobile', function(e){
							e.preventDefault();
							if($('#_autocompleteSearchMobileToggle').val() != '')
							{
								$('#_searchFormMobileToggle').submit();
							}
						})
					});
				</script>
			
		<div class="autocomplete-suggestions" style="position: absolute; display: none; width: 0px; max-height: 300px; z-index: 9999;"></div></form>
	</div>
</div>

</header>
<!-- end main-header --><!-- BLOCK:2267e6581d6ddaf7035805b824e7409c end -->
			
<!-- category page start -->
 

		<div class="container-h container-bg breadcrumb-box clearfix  -g-breadcrumbs-container">
			<div class="breadcrumb breadcrumb2 bread-static">
				<div class="breadcrumbs-box">
					<ol>
						<li><a href="https://www.petmax.ro/">Home&nbsp;/&nbsp;</a></li>

													<li><a href="https://www.petmax.ro/hrana-accesorii-pisici">Pisici&nbsp;/&nbsp;</a></li>
																											<li class="active">Hrana Uscata Pisici</li>
													
											</ol>
				</div>
			</div>
		</div>
 
<div id="category-page" class="container-h container-bg  ">
	<div class="row">

		<div class="category-content col-sm-9 col-xs-12 fr">

						
										<h1 class="catTitle"> Hrana Uscata Pisici </h1>
			
					</div>

		
			<div class="filter-group col-sm-3 col-xs-12" id="nav-filter">
				<div class="filter-holder">
															<div class="filter box -g-category-sidebar-categories -g-category-sidebar-leaf" data-filterkey="categories">
											<div class="title-h line">
																							 											<p class="title" data-categoryimage="">
											Hrana Uscata Pisici
										</p>
																														</div>
					
					<ul class="option-group cat ignoreMore">
																																																																																																																																																																																																																																				

																																																									<li>
												<a class="active-account" href="https://www.petmax.ro/hrana-uscata-pisici">
													Hrana Uscata Pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/hrana-umeda-pisici">
													Hrana Umeda
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/diete-veterinare-pisici">
													Diete veterinare pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/lapte-praf-pisici">
													Lapte Pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/farmacie-veterinara-pisici">
													Farmacie Pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/igiena-si-ingrijire-pisici">
													Igiena si ingrijire pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/accesorii-pisici">
													Accesorii Pisici
												</a>
												<span></span>
											</li>
																																																																								<li>
												<a href="https://www.petmax.ro/recompense-delicioase-pisici">
													Recompense Delicioase
												</a>
												<span></span>
											</li>
																																													</ul>
				</div>
					
		
			
																																					<div class="filter box " data-filterkey="Pret">
								<div class="title-h">
									<p class="title">
										Pret
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__labelprice-0-50">
														<div class="new-checkbox fl"><input id="__labelprice-0-50" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p0-50?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p0-50" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p0-50?_crawl=0" class="-g-filter-label" data-filtervalue="p0-50">Sub 50 Lei</a>
																													<span>(106)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelprice-50-100">
														<div class="new-checkbox fl"><input id="__labelprice-50-100" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p50-100?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p50-100" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p50-100?_crawl=0" class="-g-filter-label" data-filtervalue="p50-100">50 Lei - 100 Lei</a>
																													<span>(74)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelprice-100-150">
														<div class="new-checkbox fl"><input id="__labelprice-100-150" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p100-150?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p100-150" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p100-150?_crawl=0" class="-g-filter-label" data-filtervalue="p100-150">100 Lei - 150 Lei</a>
																													<span>(40)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelprice-150-200">
														<div class="new-checkbox fl"><input id="__labelprice-150-200" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p150-200?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p150-200" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p150-200?_crawl=0" class="-g-filter-label" data-filtervalue="p150-200">150 Lei - 200 Lei</a>
																													<span>(42)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelprice-200-250">
														<div class="new-checkbox fl"><input id="__labelprice-200-250" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p200-250?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p200-250" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p200-250?_crawl=0" class="-g-filter-label" data-filtervalue="p200-250">200 Lei - 250 Lei</a>
																													<span>(37)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelprice-250-300">
														<div class="new-checkbox fl"><input id="__labelprice-250-300" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p250-300?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p250-300" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p250-300?_crawl=0" class="-g-filter-label" data-filtervalue="p250-300">250 Lei - 300 Lei</a>
																													<span>(19)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelprice-300-400">
														<div class="new-checkbox fl"><input id="__labelprice-300-400" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p300-400?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p300-400" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p300-400?_crawl=0" class="-g-filter-label" data-filtervalue="p300-400">300 Lei - 400 Lei</a>
																													<span>(31)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelprice-400-500">
														<div class="new-checkbox fl"><input id="__labelprice-400-500" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p400-500?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p400-500" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p400-500?_crawl=0" class="-g-filter-label" data-filtervalue="p400-500">400 Lei - 500 Lei</a>
																													<span>(13)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelprice-500-750">
														<div class="new-checkbox fl"><input id="__labelprice-500-750" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/p500-750?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="p500-750" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/p500-750?_crawl=0" class="-g-filter-label" data-filtervalue="p500-750">500 Lei - 750 Lei</a>
																													<span>(2)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Producatori">
								<div class="title-h">
									<p class="title">
										Producatori
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__labelbrand-41">
														<div class="new-checkbox fl"><input id="__labelbrand-41" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/hrana-uscata-pentru-animale-acana?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="hrana-uscata-pentru-animale-acana" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/hrana-uscata-pentru-animale-acana?_crawl=0" class="-g-filter-label" data-filtervalue="hrana-uscata-pentru-animale-acana">Acana</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelbrand-1">
														<div class="new-checkbox fl"><input id="__labelbrand-1" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/advance?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="advance" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/advance?_crawl=0" class="-g-filter-label" data-filtervalue="advance">Advance</a>
																													<span>(12)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelbrand-251">
														<div class="new-checkbox fl"><input id="__labelbrand-251" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/amity?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="amity" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/amity?_crawl=0" class="-g-filter-label" data-filtervalue="amity">Amity</a>
																													<span>(12)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelbrand-75">
														<div class="new-checkbox fl"><input id="__labelbrand-75" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/applaws?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="applaws" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/applaws?_crawl=0" class="-g-filter-label" data-filtervalue="applaws">Applaws</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__labelbrand-213">
														<div class="new-checkbox fl"><input id="__labelbrand-213" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/biopet-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="biopet-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/biopet-5?_crawl=0" class="-g-filter-label" data-filtervalue="biopet-5">BioPet</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-215">
														<div class="new-checkbox fl"><input id="__labelbrand-215" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/bonacibo?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="bonacibo" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/bonacibo?_crawl=0" class="-g-filter-label" data-filtervalue="bonacibo">BonaCibo</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-252">
														<div class="new-checkbox fl"><input id="__labelbrand-252" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/bravery?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="bravery" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/bravery?_crawl=0" class="-g-filter-label" data-filtervalue="bravery">Bravery</a>
																													<span>(13)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-142">
														<div class="new-checkbox fl"><input id="__labelbrand-142" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/brit?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="brit" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/brit?_crawl=0" class="-g-filter-label" data-filtervalue="brit">Brit</a>
																													<span>(24)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-125">
														<div class="new-checkbox fl"><input id="__labelbrand-125" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/bungener?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="bungener" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/bungener?_crawl=0" class="-g-filter-label" data-filtervalue="bungener">Bungener</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-146">
														<div class="new-checkbox fl"><input id="__labelbrand-146" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/carnilove?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="carnilove" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/carnilove?_crawl=0" class="-g-filter-label" data-filtervalue="carnilove">Carnilove</a>
																													<span>(22)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-186">
														<div class="new-checkbox fl"><input id="__labelbrand-186" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/cherie?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="cherie" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/cherie?_crawl=0" class="-g-filter-label" data-filtervalue="cherie">Cherie</a>
																													<span>(8)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-28">
														<div class="new-checkbox fl"><input id="__labelbrand-28" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/dolina?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="dolina" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/dolina?_crawl=0" class="-g-filter-label" data-filtervalue="dolina">Dolina</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-43">
														<div class="new-checkbox fl"><input id="__labelbrand-43" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/equilibrio?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="equilibrio" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/equilibrio?_crawl=0" class="-g-filter-label" data-filtervalue="equilibrio">Equilibrio</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-52">
														<div class="new-checkbox fl"><input id="__labelbrand-52" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/hill-s?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="hill-s" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/hill-s?_crawl=0" class="-g-filter-label" data-filtervalue="hill-s">Hill's</a>
																													<span>(41)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-204">
														<div class="new-checkbox fl"><input id="__labelbrand-204" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/hill-s-pet-nutrition?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="hill-s-pet-nutrition" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/hill-s-pet-nutrition?_crawl=0" class="-g-filter-label" data-filtervalue="hill-s-pet-nutrition">Hill's Pet Nutrition</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-231">
														<div class="new-checkbox fl"><input id="__labelbrand-231" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/kittix?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="kittix" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/kittix?_crawl=0" class="-g-filter-label" data-filtervalue="kittix">Kittix</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-161">
														<div class="new-checkbox fl"><input id="__labelbrand-161" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/libra?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="libra" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/libra?_crawl=0" class="-g-filter-label" data-filtervalue="libra">Libra</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-153">
														<div class="new-checkbox fl"><input id="__labelbrand-153" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/lolopets?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="lolopets" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/lolopets?_crawl=0" class="-g-filter-label" data-filtervalue="lolopets">LoloPets</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-157">
														<div class="new-checkbox fl"><input id="__labelbrand-157" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/matisse?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="matisse" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/matisse?_crawl=0" class="-g-filter-label" data-filtervalue="matisse">Matisse</a>
																													<span>(12)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-258">
														<div class="new-checkbox fl"><input id="__labelbrand-258" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/nashiday?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="nashiday" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/nashiday?_crawl=0" class="-g-filter-label" data-filtervalue="nashiday">NashiDay</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-250">
														<div class="new-checkbox fl"><input id="__labelbrand-250" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/nutribest?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="nutribest" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/nutribest?_crawl=0" class="-g-filter-label" data-filtervalue="nutribest">Nutribest</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-42">
														<div class="new-checkbox fl"><input id="__labelbrand-42" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/orijen?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="orijen" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/orijen?_crawl=0" class="-g-filter-label" data-filtervalue="orijen">Orijen</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-2">
														<div class="new-checkbox fl"><input id="__labelbrand-2" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pro-plan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pro-plan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pro-plan?_crawl=0" class="-g-filter-label" data-filtervalue="pro-plan">PRO PLAN</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-5">
														<div class="new-checkbox fl"><input id="__labelbrand-5" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/purina?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="purina" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/purina?_crawl=0" class="-g-filter-label" data-filtervalue="purina">PURINA</a>
																													<span>(24)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-107">
														<div class="new-checkbox fl"><input id="__labelbrand-107" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/reflex?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="reflex" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/reflex?_crawl=0" class="-g-filter-label" data-filtervalue="reflex">Reflex</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-8">
														<div class="new-checkbox fl"><input id="__labelbrand-8" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/romvac?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="romvac" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/romvac?_crawl=0" class="-g-filter-label" data-filtervalue="romvac">Romvac</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-3">
														<div class="new-checkbox fl"><input id="__labelbrand-3" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/royal-canin?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="royal-canin" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin?_crawl=0" class="-g-filter-label" data-filtervalue="royal-canin">Royal Canin</a>
																													<span>(95)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-49">
														<div class="new-checkbox fl"><input id="__labelbrand-49" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/taste-of-the-wild?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="taste-of-the-wild" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/taste-of-the-wild?_crawl=0" class="-g-filter-label" data-filtervalue="taste-of-the-wild">Taste of the Wild</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-131">
														<div class="new-checkbox fl"><input id="__labelbrand-131" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/tropicat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="tropicat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/tropicat?_crawl=0" class="-g-filter-label" data-filtervalue="tropicat">Tropicat</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-183">
														<div class="new-checkbox fl"><input id="__labelbrand-183" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/unica-classe-183?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="unica-classe-183" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/unica-classe-183?_crawl=0" class="-g-filter-label" data-filtervalue="unica-classe-183">Unica Classe</a>
																													<span>(10)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-11">
														<div class="new-checkbox fl"><input id="__labelbrand-11" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vet-expert?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vet-expert" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vet-expert?_crawl=0" class="-g-filter-label" data-filtervalue="vet-expert">VET EXPERT</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-64">
														<div class="new-checkbox fl"><input id="__labelbrand-64" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vetriscience?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vetriscience" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vetriscience?_crawl=0" class="-g-filter-label" data-filtervalue="vetriscience">VetriScience</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-83">
														<div class="new-checkbox fl"><input id="__labelbrand-83" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vitakraft?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vitakraft" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vitakraft?_crawl=0" class="-g-filter-label" data-filtervalue="vitakraft">VitaKraft</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-260">
														<div class="new-checkbox fl"><input id="__labelbrand-260" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/zaza?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="zaza" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/zaza?_crawl=0" class="-g-filter-label" data-filtervalue="zaza">Zaza</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__labelbrand-259">
														<div class="new-checkbox fl"><input id="__labelbrand-259" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/zuzicat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="zuzicat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/zuzicat?_crawl=0" class="-g-filter-label" data-filtervalue="zuzicat">ZuziCat</a>
																													<span>(4)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Rating">
								<div class="title-h">
									<p class="title">
										Rating
									</p>
								</div>

																	<ul class="option-group option-imageAndText-group ">
										 																							<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r4-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r4-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r4-5?_crawl=0" class="-g-filter-label" data-filtervalue="r4-5">Peste
															<div class="rating">
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(54)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r3-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r3-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r3-5?_crawl=0" class="-g-filter-label" data-filtervalue="r3-5">Peste
															<div class="rating">
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(55)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r2-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r2-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r2-5?_crawl=0" class="-g-filter-label" data-filtervalue="r2-5">Peste
															<div class="rating">
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(55)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r1-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r1-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r1-5?_crawl=0" class="-g-filter-label" data-filtervalue="r1-5">Peste
															<div class="rating">
																																	<i class="fa fa-star on" aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(55)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/r0-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="r0-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/r0-5?_crawl=0" class="-g-filter-label" data-filtervalue="r0-5">Peste
															<div class="rating">
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																																	<i class="fa fa-star " aria-hidden="true"></i>
																															</div>
														</a>
																													<span>(364)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter " data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Cantitate">
								<div class="title-h">
									<p class="title">
										Cantitate
									</p>
								</div>

																	<ul class="option-group option-imageAndText-group  ">
										 																							<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/10-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="10-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/10-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="10-kg-2">
																														10 kg
														</a>
																													<span>(56)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="1-5-kg-2">
																														1.5 kg
														</a>
																													<span>(53)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/2-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="2-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/2-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="2-kg-2">
																														2 kg
														</a>
																													<span>(52)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/400-g-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="400-g-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/400-g-2?_crawl=0" class="-g-filter-label" data-filtervalue="400-g-2">
																														400 g
														</a>
																													<span>(30)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/15-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="15-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/15-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="15-kg-2">
																														15 kg
														</a>
																													<span>(20)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/3-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="3-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/3-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="3-kg-2">
																														3 kg
														</a>
																													<span>(19)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/7-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="7-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/7-kg?_crawl=0" class="-g-filter-label" data-filtervalue="7-kg">
																														7 kg
														</a>
																													<span>(14)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/4-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="4-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/4-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="4-kg-2">
																														4 kg
														</a>
																													<span>(11)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/6-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="6-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/6-kg?_crawl=0" class="-g-filter-label" data-filtervalue="6-kg">
																														6 kg
														</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/300-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="300-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/300-g?_crawl=0" class="-g-filter-label" data-filtervalue="300-g">
																														300 G
														</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/8-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="8-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/8-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="8-kg-2">
																														8 kg
														</a>
																													<span>(8)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1x80-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1x80-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1x80-g?_crawl=0" class="-g-filter-label" data-filtervalue="1x80-g">
																														1x80 g
														</a>
																													<span>(8)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/12-x-85-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="12-x-85-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/12-x-85-g?_crawl=0" class="-g-filter-label" data-filtervalue="12-x-85-g">
																														12 x 85 g
														</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-x-85-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-x-85-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-x-85-g?_crawl=0" class="-g-filter-label" data-filtervalue="1-x-85-g">
																														1 x 85 g
														</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-3?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5-kg-3" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-3?_crawl=0" class="-g-filter-label" data-filtervalue="1-5-kg-3">
																														1,5 kg
														</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/12-kg-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="12-kg-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/12-kg-2?_crawl=0" class="-g-filter-label" data-filtervalue="12-kg-2">
																														12 kg
														</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/85-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="85-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/85-g?_crawl=0" class="-g-filter-label" data-filtervalue="85-g">
																														85 g
														</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/800-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="800-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/800-g?_crawl=0" class="-g-filter-label" data-filtervalue="800-g">
																														800 G
														</a>
																													<span>(5)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/7-5-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="7-5-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/7-5-kg?_crawl=0" class="-g-filter-label" data-filtervalue="7-5-kg">
																														7.5 kg
														</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-kg-4?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-kg-4" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-kg-4?_crawl=0" class="-g-filter-label" data-filtervalue="1-kg-4">
																														1 kg
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/10-2-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="10-2-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/10-2-kg?_crawl=0" class="-g-filter-label" data-filtervalue="10-2-kg">
																														10+2 kg
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-8-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-8-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-8-kg?_crawl=0" class="-g-filter-label" data-filtervalue="1-8-kg">
																														1.8 kg
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/350-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="350-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/350-g?_crawl=0" class="-g-filter-label" data-filtervalue="350-g">
																														350 g
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/6-6-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="6-6-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/6-6-kg?_crawl=0" class="-g-filter-label" data-filtervalue="6-6-kg">
																														6.6 kg
														</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/4-5-kg-4?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="4-5-kg-4" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/4-5-kg-4?_crawl=0" class="-g-filter-label" data-filtervalue="4-5-kg-4">
																														4,5 kg
														</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/100-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="100-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/100-g?_crawl=0" class="-g-filter-label" data-filtervalue="100-g">
																														100 g
														</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/5-4-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="5-4-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/5-4-kg?_crawl=0" class="-g-filter-label" data-filtervalue="5-4-kg">
																														5,4 kg
														</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/3-5-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="3-5-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/3-5-kg?_crawl=0" class="-g-filter-label" data-filtervalue="3-5-kg">
																														3.5 kg
														</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/10kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="10kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/10kg?_crawl=0" class="-g-filter-label" data-filtervalue="10kg">
																														10kg
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/8-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="8-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/8-g?_crawl=0" class="-g-filter-label" data-filtervalue="8-g">
																														8 g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/2-5-kg-3?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="2-5-kg-3" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/2-5-kg-3?_crawl=0" class="-g-filter-label" data-filtervalue="2-5-kg-3">
																														2.5 kg
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5-g?_crawl=0" class="-g-filter-label" data-filtervalue="1-5-g">
																														1.5 g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1x156-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1x156-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1x156-g?_crawl=0" class="-g-filter-label" data-filtervalue="1x156-g">
																														1x156 g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5?_crawl=0" class="-g-filter-label" data-filtervalue="1-5">
																														1.5
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-4?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-5-kg-4" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-5-kg-4?_crawl=0" class="-g-filter-label" data-filtervalue="1-5-kg-4">
																														1.5  kg
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/80-bucati-2?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="80-bucati-2" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/80-bucati-2?_crawl=0" class="-g-filter-label" data-filtervalue="80-bucati-2">
																														80 Bucati
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/30-comprimate?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="30-comprimate" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/30-comprimate?_crawl=0" class="-g-filter-label" data-filtervalue="30-comprimate">
																														30 comprimate
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/180-tablete?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="180-tablete" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/180-tablete?_crawl=0" class="-g-filter-label" data-filtervalue="180-tablete">
																														180 Tablete
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/3-buc?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="3-buc" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/3-buc?_crawl=0" class="-g-filter-label" data-filtervalue="3-buc">
																														3 buc
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/300g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="300g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/300g?_crawl=0" class="-g-filter-label" data-filtervalue="300g">
																														300g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/5-ml?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="5-ml" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/5-ml?_crawl=0" class="-g-filter-label" data-filtervalue="5-ml">
																														5 ml
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/1-2-kg?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="1-2-kg" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/1-2-kg?_crawl=0" class="-g-filter-label" data-filtervalue="1-2-kg">
																														1.2 kg
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="">
														<div class="new-checkbox fl"><input type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/750-g?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="750-g" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/750-g?_crawl=0" class="-g-filter-label" data-filtervalue="750-g">
																														750 g
														</a>
																													<span>(1)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Actiune">
								<div class="title-h">
									<p class="title">
										Actiune
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__label118">
														<div class="new-checkbox fl"><input id="__label118" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/capuse?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="capuse" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/capuse?_crawl=0" class="-g-filter-label" data-filtervalue="capuse">Capuse</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label119">
														<div class="new-checkbox fl"><input id="__label119" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pureci?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pureci" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pureci?_crawl=0" class="-g-filter-label" data-filtervalue="pureci">Pureci</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label120">
														<div class="new-checkbox fl"><input id="__label120" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/paduchi?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="paduchi" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/paduchi?_crawl=0" class="-g-filter-label" data-filtervalue="paduchi">paduchi</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label150">
														<div class="new-checkbox fl"><input id="__label150" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/articulatii?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="articulatii" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/articulatii?_crawl=0" class="-g-filter-label" data-filtervalue="articulatii">Articulatii</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label154">
														<div class="new-checkbox fl"><input id="__label154" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/piele-si-blana?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="piele-si-blana" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/piele-si-blana?_crawl=0" class="-g-filter-label" data-filtervalue="piele-si-blana">Piele si blana</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label161">
														<div class="new-checkbox fl"><input id="__label161" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/controlul-greutatii?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="controlul-greutatii" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/controlul-greutatii?_crawl=0" class="-g-filter-label" data-filtervalue="controlul-greutatii">Controlul greutatii</a>
																													<span>(13)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label194">
														<div class="new-checkbox fl"><input id="__label194" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/digestie?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="digestie" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/digestie?_crawl=0" class="-g-filter-label" data-filtervalue="digestie">Digestie</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label256">
														<div class="new-checkbox fl"><input id="__label256" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/sistem-digestiv?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="sistem-digestiv" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/sistem-digestiv?_crawl=0" class="-g-filter-label" data-filtervalue="sistem-digestiv">Sistem Digestiv</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label387">
														<div class="new-checkbox fl"><input id="__label387" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/afectiuni-digestive?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="afectiuni-digestive" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/afectiuni-digestive?_crawl=0" class="-g-filter-label" data-filtervalue="afectiuni-digestive">Afectiuni Digestive</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label392">
														<div class="new-checkbox fl"><input id="__label392" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/probleme-urinare?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="probleme-urinare" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/probleme-urinare?_crawl=0" class="-g-filter-label" data-filtervalue="probleme-urinare">Probleme urinare</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label659">
														<div class="new-checkbox fl"><input id="__label659" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ajuta-la-o-digestie-buna?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ajuta-la-o-digestie-buna" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ajuta-la-o-digestie-buna?_crawl=0" class="-g-filter-label" data-filtervalue="ajuta-la-o-digestie-buna">Ajuta la o digestie buna</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label701">
														<div class="new-checkbox fl"><input id="__label701" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/eliminare-ghemuri?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="eliminare-ghemuri" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/eliminare-ghemuri?_crawl=0" class="-g-filter-label" data-filtervalue="eliminare-ghemuri">Eliminare ghemuri</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label867">
														<div class="new-checkbox fl"><input id="__label867" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pisici-castrate?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pisici-castrate" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pisici-castrate?_crawl=0" class="-g-filter-label" data-filtervalue="pisici-castrate">Pisici castrate</a>
																													<span>(2)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Aroma">
								<div class="title-h">
									<p class="title">
										Aroma
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__label38">
														<div class="new-checkbox fl"><input id="__label38" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui?_crawl=0" class="-g-filter-label" data-filtervalue="pui">Pui</a>
																													<span>(50)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label92">
														<div class="new-checkbox fl"><input id="__label92" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/proteina-animala?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="proteina-animala" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/proteina-animala?_crawl=0" class="-g-filter-label" data-filtervalue="proteina-animala">Proteina Animala</a>
																													<span>(34)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label45">
														<div class="new-checkbox fl"><input id="__label45" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/somon?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="somon" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/somon?_crawl=0" class="-g-filter-label" data-filtervalue="somon">Somon</a>
																													<span>(19)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label43">
														<div class="new-checkbox fl"><input id="__label43" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/curcan?_crawl=0" class="-g-filter-label" data-filtervalue="curcan">Curcan</a>
																													<span>(7)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label41">
														<div class="new-checkbox fl"><input id="__label41" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/rata?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="rata" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/rata?_crawl=0" class="-g-filter-label" data-filtervalue="rata">Rata</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label180">
														<div class="new-checkbox fl"><input id="__label180" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-peste-oua?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-peste-oua" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-peste-oua?_crawl=0" class="-g-filter-label" data-filtervalue="pui-peste-oua">Pui, peste, oua</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label174">
														<div class="new-checkbox fl"><input id="__label174" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-curcan?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-curcan">Pui si curcan</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label685">
														<div class="new-checkbox fl"><input id="__label685" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton-si-somon?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton-si-somon" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton-si-somon?_crawl=0" class="-g-filter-label" data-filtervalue="ton-si-somon">Ton si somon</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label39">
														<div class="new-checkbox fl"><input id="__label39" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/peste?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="peste" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/peste?_crawl=0" class="-g-filter-label" data-filtervalue="peste">Peste</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label210">
														<div class="new-checkbox fl"><input id="__label210" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-orez?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-orez" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-orez?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-orez">Pui si Orez</a>
																													<span>(4)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label40">
														<div class="new-checkbox fl"><input id="__label40" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/miel?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="miel" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/miel?_crawl=0" class="-g-filter-label" data-filtervalue="miel">Miel</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label2099">
														<div class="new-checkbox fl"><input id="__label2099" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/crap-si-pastrav?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="crap-si-pastrav" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/crap-si-pastrav?_crawl=0" class="-g-filter-label" data-filtervalue="crap-si-pastrav">Crap si pastrav</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1163">
														<div class="new-checkbox fl"><input id="__label1163" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/rata-si-curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="rata-si-curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/rata-si-curcan?_crawl=0" class="-g-filter-label" data-filtervalue="rata-si-curcan">Rata si curcan</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label373">
														<div class="new-checkbox fl"><input id="__label373" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-iepure?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-iepure" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-iepure?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-iepure">Pui si iepure</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1421">
														<div class="new-checkbox fl"><input id="__label1421" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/miel-si-mistret?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="miel-si-mistret" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/miel-si-mistret?_crawl=0" class="-g-filter-label" data-filtervalue="miel-si-mistret">Miel si mistret</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1164">
														<div class="new-checkbox fl"><input id="__label1164" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/somon-si-curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="somon-si-curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/somon-si-curcan?_crawl=0" class="-g-filter-label" data-filtervalue="somon-si-curcan">Somon si curcan</a>
																													<span>(3)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label823">
														<div class="new-checkbox fl"><input id="__label823" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pastrav-si-somon-afumat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pastrav-si-somon-afumat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pastrav-si-somon-afumat?_crawl=0" class="-g-filter-label" data-filtervalue="pastrav-si-somon-afumat">Pastrav si somon afumat</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label46">
														<div class="new-checkbox fl"><input id="__label46" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton?_crawl=0" class="-g-filter-label" data-filtervalue="ton">Ton</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label47">
														<div class="new-checkbox fl"><input id="__label47" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vita?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vita" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vita?_crawl=0" class="-g-filter-label" data-filtervalue="vita">Vita</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label824">
														<div class="new-checkbox fl"><input id="__label824" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/prepelita-si-rata?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="prepelita-si-rata" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/prepelita-si-rata?_crawl=0" class="-g-filter-label" data-filtervalue="prepelita-si-rata">Prepelita si rata</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label822">
														<div class="new-checkbox fl"><input id="__label822" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/vanat-si-somon-afumat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="vanat-si-somon-afumat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/vanat-si-somon-afumat?_crawl=0" class="-g-filter-label" data-filtervalue="vanat-si-somon-afumat">vanat si somon afumat</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1280">
														<div class="new-checkbox fl"><input id="__label1280" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/somon-si-ton?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="somon-si-ton" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/somon-si-ton?_crawl=0" class="-g-filter-label" data-filtervalue="somon-si-ton">Somon si ton</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1305">
														<div class="new-checkbox fl"><input id="__label1305" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/curcan-si-pui?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="curcan-si-pui" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/curcan-si-pui?_crawl=0" class="-g-filter-label" data-filtervalue="curcan-si-pui">Curcan si pui</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label211">
														<div class="new-checkbox fl"><input id="__label211" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/miel-si-orez?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="miel-si-orez" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/miel-si-orez?_crawl=0" class="-g-filter-label" data-filtervalue="miel-si-orez">Miel si Orez</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label2093">
														<div class="new-checkbox fl"><input id="__label2093" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/mix?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="mix" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/mix?_crawl=0" class="-g-filter-label" data-filtervalue="mix">Mix</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1422">
														<div class="new-checkbox fl"><input id="__label1422" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ren?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ren" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ren?_crawl=0" class="-g-filter-label" data-filtervalue="ren">Ren</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label415">
														<div class="new-checkbox fl"><input id="__label415" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-curcan?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-curcan" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-curcan?_crawl=0" class="-g-filter-label" data-filtervalue="pui-curcan">Pui, Curcan</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1402">
														<div class="new-checkbox fl"><input id="__label1402" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton-cu-fasole-verde?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton-cu-fasole-verde" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton-cu-fasole-verde?_crawl=0" class="-g-filter-label" data-filtervalue="ton-cu-fasole-verde">Ton cu fasole verde</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1401">
														<div class="new-checkbox fl"><input id="__label1401" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-cu-spanac?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-cu-spanac" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-cu-spanac?_crawl=0" class="-g-filter-label" data-filtervalue="pui-cu-spanac">Pui cu spanac</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1400">
														<div class="new-checkbox fl"><input id="__label1400" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-in-sos-de-dovleac?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-in-sos-de-dovleac" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-in-sos-de-dovleac?_crawl=0" class="-g-filter-label" data-filtervalue="pui-in-sos-de-dovleac">Pui in sos de dovleac</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1399">
														<div class="new-checkbox fl"><input id="__label1399" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton-si-morcovi?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton-si-morcovi" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton-si-morcovi?_crawl=0" class="-g-filter-label" data-filtervalue="ton-si-morcovi">Ton si Morcovi</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1206">
														<div class="new-checkbox fl"><input id="__label1206" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/piept-de-pui?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="piept-de-pui" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/piept-de-pui?_crawl=0" class="-g-filter-label" data-filtervalue="piept-de-pui">piept de pui</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label480">
														<div class="new-checkbox fl"><input id="__label480" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/ton-si-creveti?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="ton-si-creveti" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/ton-si-creveti?_crawl=0" class="-g-filter-label" data-filtervalue="ton-si-creveti">Ton si Creveti</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label788">
														<div class="new-checkbox fl"><input id="__label788" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-ficat-in-sos?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-ficat-in-sos" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-ficat-in-sos?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-ficat-in-sos">Pui si ficat in sos</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label1140">
														<div class="new-checkbox fl"><input id="__label1140" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/pui-si-branza?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="pui-si-branza" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/pui-si-branza?_crawl=0" class="-g-filter-label" data-filtervalue="pui-si-branza">Pui si Branza</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label873">
														<div class="new-checkbox fl"><input id="__label873" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/iepure-si-rata?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="iepure-si-rata" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/iepure-si-rata?_crawl=0" class="-g-filter-label" data-filtervalue="iepure-si-rata">Iepure si rata</a>
																													<span>(1)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Varsta">
								<div class="title-h">
									<p class="title">
										Varsta
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__label36">
														<div class="new-checkbox fl"><input id="__label36" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/adult?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="adult" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/adult?_crawl=0" class="-g-filter-label" data-filtervalue="adult">Adult</a>
																													<span>(166)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label98">
														<div class="new-checkbox fl"><input id="__label98" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/adult-senior?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="adult-senior" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/adult-senior?_crawl=0" class="-g-filter-label" data-filtervalue="adult-senior">Adult, Senior</a>
																													<span>(63)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label59">
														<div class="new-checkbox fl"><input id="__label59" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/junior-kitten?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="junior-kitten" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/junior-kitten?_crawl=0" class="-g-filter-label" data-filtervalue="junior-kitten">Junior (Kitten)</a>
																													<span>(26)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label302">
														<div class="new-checkbox fl"><input id="__label302" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/toate-varstele?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="toate-varstele" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/toate-varstele?_crawl=0" class="-g-filter-label" data-filtervalue="toate-varstele">Toate varstele</a>
																													<span>(17)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label1236">
														<div class="new-checkbox fl"><input id="__label1236" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/kitten?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="kitten" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/kitten?_crawl=0" class="-g-filter-label" data-filtervalue="kitten">Kitten</a>
																													<span>(10)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label35">
														<div class="new-checkbox fl"><input id="__label35" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/junior?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="junior" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/junior?_crawl=0" class="-g-filter-label" data-filtervalue="junior">Junior</a>
																													<span>(8)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label102">
														<div class="new-checkbox fl"><input id="__label102" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/junior-adult-senior?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="junior-adult-senior" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/junior-adult-senior?_crawl=0" class="-g-filter-label" data-filtervalue="junior-adult-senior">Junior, Adult, Senior</a>
																													<span>(6)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label37">
														<div class="new-checkbox fl"><input id="__label37" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/senior?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="senior" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/senior?_crawl=0" class="-g-filter-label" data-filtervalue="senior">Senior</a>
																													<span>(5)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
																																	<div class="filter box " data-filterkey="Tip prezentare">
								<div class="title-h">
									<p class="title">
										Tip prezentare
									</p>
								</div>

																	<ul class="option-group   ">
																																	<li class="">
													<label for="__label60">
														<div class="new-checkbox fl"><input id="__label60" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/sac?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="sac" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/sac?_crawl=0" class="-g-filter-label" data-filtervalue="sac">Sac</a>
																													<span>(300)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label149">
														<div class="new-checkbox fl"><input id="__label149" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/punga?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="punga" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/punga?_crawl=0" class="-g-filter-label" data-filtervalue="punga">Punga</a>
																													<span>(27)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label93">
														<div class="new-checkbox fl"><input id="__label93" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/plic?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="plic" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/plic?_crawl=0" class="-g-filter-label" data-filtervalue="plic">Plic</a>
																													<span>(17)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label107">
														<div class="new-checkbox fl"><input id="__label107" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/conserva?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="conserva" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/conserva?_crawl=0" class="-g-filter-label" data-filtervalue="conserva">Conserva</a>
																													<span>(9)</span>
																											</label>
												</li>
																																												<li class="">
													<label for="__label134">
														<div class="new-checkbox fl"><input id="__label134" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/comprimat?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="comprimat" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/comprimat?_crawl=0" class="-g-filter-label" data-filtervalue="comprimat">Comprimat</a>
																													<span>(2)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label872">
														<div class="new-checkbox fl"><input id="__label872" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/baton?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="baton" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/baton?_crawl=0" class="-g-filter-label" data-filtervalue="baton">Baton</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label716">
														<div class="new-checkbox fl"><input id="__label716" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/servetele-umede?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="servetele-umede" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/servetele-umede?_crawl=0" class="-g-filter-label" data-filtervalue="servetele-umede">Servetele umede</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label237">
														<div class="new-checkbox fl"><input id="__label237" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/sticla?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="sticla" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/sticla?_crawl=0" class="-g-filter-label" data-filtervalue="sticla">Sticla</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label103">
														<div class="new-checkbox fl"><input id="__label103" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/cutie?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="cutie" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/cutie?_crawl=0" class="-g-filter-label" data-filtervalue="cutie">Cutie</a>
																													<span>(1)</span>
																											</label>
												</li>
																																												<li class="filter-hide">
													<label for="__label80">
														<div class="new-checkbox fl"><input id="__label80" type="checkbox" value="https://www.petmax.ro/hrana-uscata-pisici/tub?_crawl=0" class="-g-filter-input styleApplied" data-baseurl="tub" data-addnocrawl="1"></div>
														<a href="https://www.petmax.ro/hrana-uscata-pisici/tub?_crawl=0" class="-g-filter-label" data-filtervalue="tub">Tub</a>
																													<span>(1)</span>
																											</label>
												</li>
																														</ul>
									<span class="more-filter visible" data-text-swap="Vezi mai putine">Vezi mai multe</span>

															</div>
														
			
		
			
		
			
		
			
		
			
		
										<script>
			$(document).ready(function(){
				$(document).on('click', '.-g-filter-input', function(e){
					let parentElement = $(this).parents('#nav-filter');
					$.Gomag.trigger('Product/Filter/Before/Redirect', {filters: $(this).val(),parent: parentElement});
					window.location = $(this).val();
				})
				})
			</script>

			
		
				</div>
			</div> <!-- end filter-section -->
		
		<div class="category-content col-sm-9 col-xs-12 fr">
									
				

								
				<div class="result-section clearfix ">

					<p class="result col"><span class="-g-category-result-prefix">Afiseaza:</span>

													<span>1-<span id="pageCountProducts">24</span></span>
							din
												<span>364</span>
						<span class="-g-category-result-sufix">produse</span>
					</p>

					
					<a href="#" class="filter-trg btn std -g-no-url"><i class="fa fa-sliders" aria-hidden="true"></i> &nbsp;Filtre</a>

										<script>
					function handleSelectionChange(sortType) {

						$.Gomag.trigger('Product/Sort/Before/Redirect', {sort: sortType});
						sortType.options[sortType.selectedIndex].value && (window.location = sortType.options[sortType.selectedIndex].value);
					};

					</script>
					<label for="orderType" class="order-type col">
						<span>Ordoneaza:</span>
						<select class="input-s" name="orderType" id="orderType" onchange="handleSelectionChange(this)">
																							<option selected="selected" value="
										https://www.petmax.ro/hrana-uscata-pisici" data-sorttype="BUYS">
									Cele mai cumparate
									</option>
																															<option value="
										https://www.petmax.ro/hrana-uscata-pisici?o=news" data-sorttype="NEWS">
									Cele mai noi
									</option>
																															<option value="
										https://www.petmax.ro/hrana-uscata-pisici?o=discount" data-sorttype="DISCOUNT">
									Discount
									</option>
																															<option value="
										https://www.petmax.ro/hrana-uscata-pisici?o=rating" data-sorttype="RATING">
									Rating
									</option>
																															<option value="
										https://www.petmax.ro/hrana-uscata-pisici?o=price-asc" data-sorttype="PRICE_ASC">
									Pret (Crescator)
									</option>
																															<option value="
										https://www.petmax.ro/hrana-uscata-pisici?o=price-desc" data-sorttype="PRICE_DESC">
									Pret (Descrescator)
									</option>
																															<option value="
										https://www.petmax.ro/hrana-uscata-pisici?o=custom-position" data-sorttype="CUSTOM_POSITION">
									Recomandate
									</option>
																					</select>
					</label>

				</div> <!-- end result-section -->
			
										
						<div class="product-listing clearfix">
				<div class="row product">
														

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-1787 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;28.27&quot;,&quot;Lei_final_price&quot;:&quot;18.38&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;5.50&quot;,&quot;Euro_final_price&quot;:&quot;3.58&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="1787">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/servetele-umede-antibacterial-pet-wet-wipes-baby-powder-pachet-80-buc.html" data-pageid="79" class="image _productMainUrl_1787  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/servetele-umede-absorbant-plus-antibacterian-pet-wipes-aloe-vera-80-bucati-copie-1787-8871.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/servetele-umede-absorbant-plus-antibacterian-pet-wipes-aloe-vera-80-bucati-copie-1787-8871.jpg" loading="lazy" alt="Hrana Uscata Pisici - Servetele umede Antibacterial Pet WET Wipes, BABY POWDER- pachet 80 buc" title="Servetele umede Antibacterial Pet WET Wipes, BABY POWDER- pachet 80 buc" class="img-responsive listImage _productMainImage_1787" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-1787">
																					<span class="icon discount bg-main -g-icon-discount-1787">-35%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-1787">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/vet-expert" class="brand ">VET EXPERT</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/servetele-umede-antibacterial-pet-wet-wipes-baby-powder-pachet-80-buc.html" data-pageid="79" class="title _productUrl_1787 " data-block="ListingName">Servetele umede Antibacterial Pet WET Wipes, BABY POWDER- pachet 80 buc</a></h2>
																					<div class="price  -g-list-price-1787" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-1787">28,27 Lei</s>
										<span class="text-main -g-product-box-final-price-1787">18,38 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-1787 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=1787'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-252 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;115.89&quot;,&quot;Lei_final_price&quot;:&quot;84.60&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;22.55&quot;,&quot;Euro_final_price&quot;:&quot;16.46&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="252">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-2-kg.html" data-pageid="79" class="image _productMainUrl_252  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canine-Feline-Sterilised-37,-2-kg.jpg-252-2856.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canine-Feline-Sterilised-37,-2-kg.jpg-252-2856.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Feline Sterilised 37, 2 kg" title="Royal Canin Feline Sterilised 37, 2 kg" class="img-responsive listImage _productMainImage_252" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-252">
																					<span class="icon discount bg-main -g-icon-discount-252">-27%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-252">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-2-kg.html" data-pageid="79" class="title _productUrl_252 " data-block="ListingName">Royal Canin Feline Sterilised 37, 2 kg</a></h2>
																					<div class="price  -g-list-price-252" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-252">115,89 Lei</s>
										<span class="text-main -g-product-box-final-price-252">84,60 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-252 hide"></span>
									
																																</div>
										
									<div class="rating">
						<div class="total-rate">
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
															<span class="fullRate" style="width:100%;">
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
								</span>
													</div>
													<span class="-g-listing-review-count "><b>(2)</b></span>
											</div>
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=252'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-243 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;30.45&quot;,&quot;Lei_final_price&quot;:&quot;28.32&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;5.92&quot;,&quot;Euro_final_price&quot;:&quot;5.51&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="243">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-kitten-400-g.html" data-pageid="79" class="image _productMainUrl_243  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-kitten-400-g-198613.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-kitten-400-g-198613.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Kitten, 400 g" title="Royal Canin Kitten, 400 g" class="img-responsive listImage _productMainImage_243" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-243">
																					<span class="icon discount bg-main -g-icon-discount-243">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-243">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-kitten-400-g.html" data-pageid="79" class="title _productUrl_243 " data-block="ListingName">Royal Canin Kitten, 400 g</a></h2>
																					<div class="price  -g-list-price-243" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-243">30,45 Lei</s>
										<span class="text-main -g-product-box-final-price-243">28,32 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-243 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=243'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-57 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;315.69&quot;,&quot;Lei_final_price&quot;:&quot;202.65&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;61.42&quot;,&quot;Euro_final_price&quot;:&quot;39.43&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="57">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/cat-chow-adult-ton-si-somon-15-kg.html" data-pageid="79" class="image _productMainUrl_57  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/cat-chow-adult-ton-si-somon-15-kg-57-4124.png" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/cat-chow-adult-ton-si-somon-15-kg-57-4124.png" loading="lazy" alt="Hrana Uscata Pisici - Cat Chow Adult Ton si Somon 15 kg" title="Cat Chow Adult Ton si Somon 15 kg" class="img-responsive listImage _productMainImage_57" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-57">
																					<span class="icon discount bg-main -g-icon-discount-57">-36%</span>

													
						
																																																																				</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-57">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/purina" class="brand ">PURINA</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/cat-chow-adult-ton-si-somon-15-kg.html" data-pageid="79" class="title _productUrl_57 " data-block="ListingName">Cat Chow Adult Ton si Somon 15 kg</a></h2>
																					<div class="price  -g-list-price-57" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-57">315,69 Lei</s>
										<span class="text-main -g-product-box-final-price-57">202,65 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-57 hide"></span>
									
																																</div>
										
									<div class="rating">
						<div class="total-rate">
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
															<span class="fullRate" style="width:100%;">
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
								</span>
													</div>
													<span class="-g-listing-review-count "><b>(13)</b></span>
											</div>
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=57'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-1202 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;119.45&quot;,&quot;Lei_final_price&quot;:&quot;77.64&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;23.24&quot;,&quot;Euro_final_price&quot;:&quot;15.11&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="1202">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/4t-veterinary-diet-intestinal-cat-vetexpert-2-kg.html" data-pageid="79" class="image _productMainUrl_1202  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-gastro-intestinal-cat-400-g-copie-1202-8069.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-gastro-intestinal-cat-400-g-copie-1202-8069.jpg" loading="lazy" alt="Hrana Uscata Pisici - 4T Veterinary Diet Intestinal Cat VetExpert, 2 kg" title="4T Veterinary Diet Intestinal Cat VetExpert, 2 kg" class="img-responsive listImage _productMainImage_1202" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-1202">
																					<span class="icon discount bg-main -g-icon-discount-1202">-35%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-1202">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/vet-expert" class="brand ">VET EXPERT</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/4t-veterinary-diet-intestinal-cat-vetexpert-2-kg.html" data-pageid="79" class="title _productUrl_1202 " data-block="ListingName">4T Veterinary Diet Intestinal Cat VetExpert, 2 kg</a></h2>
																					<div class="price  -g-list-price-1202" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-1202">119,45 Lei</s>
										<span class="text-main -g-product-box-final-price-1202">77,64 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-1202 hide"></span>
									
																																</div>
										
									<div class="rating">
						<div class="total-rate">
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
															<span class="fullRate" style="width:100%;">
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
								</span>
													</div>
													<span class="-g-listing-review-count "><b>(3)</b></span>
											</div>
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=1202'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-3234 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;6.54&quot;,&quot;Lei_final_price&quot;:&quot;5.36&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;1.27&quot;,&quot;Euro_final_price&quot;:&quot;1.04&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="3234">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-choise-chicken-85-g.html" data-pageid="79" class="image _productMainUrl_3234  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/brit-care-cat-fillets-in-gravy-with-hearty-duck-85-g-copie-989460.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/brit-care-cat-fillets-in-gravy-with-hearty-duck-85-g-copie-989460.jpg" loading="lazy" alt="Hrana Uscata Pisici - Brit Care Cat Fillets in Gravy Choise Chicken 85 g" title="Brit Care Cat Fillets in Gravy Choise Chicken 85 g" class="img-responsive listImage _productMainImage_3234" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-3234">
																					<span class="icon discount bg-main -g-icon-discount-3234">-18%</span>

													
						
																																											<img class="icon -g-category -g-promo-mark-6 -g-data-6" src="/domains/petmax.ro/files/mark/super-pret8070.png" data-src="https://gomagcdn.ro/domains/petmax.ro/files/mark/super-pret8070.png" loading="lazy" title="Super pret" alt="Super pret" width="45" height="45">
																																												</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-3234">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/brit" class="brand ">Brit</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-choise-chicken-85-g.html" data-pageid="79" class="title _productUrl_3234 " data-block="ListingName">Brit Care Cat Fillets in Gravy Choise Chicken 85 g</a></h2>
																					<div class="price  -g-list-price-3234" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-3234">6,54 Lei</s>
										<span class="text-main -g-product-box-final-price-3234">5,36 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-3234 hide"></span>
									
																																</div>
										
									<div class="rating">
						<div class="total-rate">
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
															<span class="fullRate" style="width:100%;">
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
								</span>
													</div>
													<span class="-g-listing-review-count "><b>(1)</b></span>
											</div>
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=3234'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-251 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;26.46&quot;,&quot;Lei_final_price&quot;:&quot;24.61&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;5.15&quot;,&quot;Euro_final_price&quot;:&quot;4.79&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="251">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-400-g.html" data-pageid="79" class="image _productMainUrl_251  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canine-Feline-Sterilised-37,--400-g.jpg-251-3621.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canine-Feline-Sterilised-37,--400-g.jpg-251-3621.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Feline Sterilised 37, 400 g" title="Royal Canin Feline Sterilised 37, 400 g" class="img-responsive listImage _productMainImage_251" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-251">
																					<span class="icon discount bg-main -g-icon-discount-251">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-251">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-400-g.html" data-pageid="79" class="title _productUrl_251 " data-block="ListingName">Royal Canin Feline Sterilised 37, 400 g</a></h2>
																					<div class="price  -g-list-price-251" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-251">26,46 Lei</s>
										<span class="text-main -g-product-box-final-price-251">24,61 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-251 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=251'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-2998 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;7.69&quot;,&quot;Lei_final_price&quot;:&quot;7.15&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;1.50&quot;,&quot;Euro_final_price&quot;:&quot;1.39&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="2998">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g.html" data-pageid="79" class="image _productMainUrl_2998  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g-399881.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g-399881.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Intense Beauty CRoyal Canin Intense Beauty Care Adult hrana umeda pisica, piele si blana sanatoase (in sos), 1 x 85 g" title="Royal Canin Intense Beauty CRoyal Canin Intense Beauty Care Adult hrana umeda pisica, piele si blana sanatoase (in sos), 1 x 85 g" class="img-responsive listImage _productMainImage_2998" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-2998">
																					<span class="icon discount bg-main -g-icon-discount-2998">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-2998">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g.html" data-pageid="79" class="title _productUrl_2998 " data-block="ListingName">ROYAL CANIN Feline Care Nutrition Hair&amp;Skin Care, plic hrană umedă pisici, piele și blană, (în sos), 1x85g</a></h2>
																					<div class="price  -g-list-price-2998" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-2998">7,69 Lei</s>
										<span class="text-main -g-product-box-final-price-2998">7,15 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-2998 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=2998'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-55 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;315.69&quot;,&quot;Lei_final_price&quot;:&quot;203.65&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;61.42&quot;,&quot;Euro_final_price&quot;:&quot;39.62&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="55">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/purina-cat-chow-pisica-adult-cu-pui-15-kg.html" data-pageid="79" class="image _productMainUrl_55  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/purina-cat-chow-pisica-adult-cu-pui-15-kg-55-2811.png" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/purina-cat-chow-pisica-adult-cu-pui-15-kg-55-2811.png" loading="lazy" alt="Hrana Uscata Pisici - Purina Cat Chow Pisica Adult cu Pui - 15 kg" title="Purina Cat Chow Pisica Adult cu Pui - 15 kg" class="img-responsive listImage _productMainImage_55" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-55">
																					<span class="icon discount bg-main -g-icon-discount-55">-35%</span>

													
						
																																																																				</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-55">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/purina" class="brand ">PURINA</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/purina-cat-chow-pisica-adult-cu-pui-15-kg.html" data-pageid="79" class="title _productUrl_55 " data-block="ListingName">Purina Cat Chow Pisica Adult cu Pui - 15 kg</a></h2>
																					<div class="price  -g-list-price-55" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-55">315,69 Lei</s>
										<span class="text-main -g-product-box-final-price-55">203,65 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-55 hide"></span>
									
																																</div>
										
									<div class="rating">
						<div class="total-rate">
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
															<span class="fullRate" style="width:100%;">
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
								</span>
													</div>
													<span class="-g-listing-review-count "><b>(14)</b></span>
											</div>
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=55'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-250 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;482.62&quot;,&quot;Lei_final_price&quot;:&quot;376.44&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;93.90&quot;,&quot;Euro_final_price&quot;:&quot;73.24&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="250">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-digestive-care-10-kg.html" data-pageid="79" class="image _productMainUrl_250  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-feline-digestive-care-10-kg-065339.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-feline-digestive-care-10-kg-065339.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Feline Digestive Care, 10 kg" title="Royal Canin Feline Digestive Care, 10 kg" class="img-responsive listImage _productMainImage_250" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-250">
																					<span class="icon discount bg-main -g-icon-discount-250">-22%</span>

													
						
																																																																				</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-250">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-digestive-care-10-kg.html" data-pageid="79" class="title _productUrl_250 " data-block="ListingName">Royal Canin Feline Digestive Care, 10 kg</a></h2>
																					<div class="price  -g-list-price-250" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-250">482,62 Lei</s>
										<span class="text-main -g-product-box-final-price-250">376,44 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-250 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=250'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-269 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;142.67&quot;,&quot;Lei_final_price&quot;:&quot;132.68&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;27.76&quot;,&quot;Euro_final_price&quot;:&quot;25.81&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="269">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-hair-skin-care-2-kg.html" data-pageid="79" class="image _productMainUrl_269  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-hair-skin-care-2-kg-351071.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-hair-skin-care-2-kg-351071.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Hair &amp; Skin Care, 2 kg" title="Royal Canin Hair &amp; Skin Care, 2 kg" class="img-responsive listImage _productMainImage_269" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-269">
																					<span class="icon discount bg-main -g-icon-discount-269">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-269">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-hair-skin-care-2-kg.html" data-pageid="79" class="title _productUrl_269 " data-block="ListingName">Royal Canin Hair &amp; Skin Care, 2 kg</a></h2>
																					<div class="price  -g-list-price-269" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-269">142,67 Lei</s>
										<span class="text-main -g-product-box-final-price-269">132,68 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-269 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=269'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-3235 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;6.31&quot;,&quot;Lei_final_price&quot;:&quot;5.36&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;1.23&quot;,&quot;Euro_final_price&quot;:&quot;1.04&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="3235">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-with-savory-salmon-85-g.html" data-pageid="79" class="image _productMainUrl_3235  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/brit-care-cat-fillets-in-gravy-choise-chicken-85-g-copie-169643.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/brit-care-cat-fillets-in-gravy-choise-chicken-85-g-copie-169643.jpg" loading="lazy" alt="Hrana Uscata Pisici - Brit Care Cat Fillets in Gravy With Savory Salmon 85 g" title="Brit Care Cat Fillets in Gravy With Savory Salmon 85 g" class="img-responsive listImage _productMainImage_3235" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-3235">
																					<span class="icon discount bg-main -g-icon-discount-3235">-15%</span>

													
						
																																											<img class="icon -g-category -g-promo-mark-6 -g-data-6" src="/domains/petmax.ro/files/mark/super-pret8070.png" data-src="https://gomagcdn.ro/domains/petmax.ro/files/mark/super-pret8070.png" loading="lazy" title="Super pret" alt="Super pret" width="45" height="45">
																																												</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-3235">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/brit" class="brand ">Brit</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-with-savory-salmon-85-g.html" data-pageid="79" class="title _productUrl_3235 " data-block="ListingName">Brit Care Cat Fillets in Gravy With Savory Salmon 85 g</a></h2>
																					<div class="price  -g-list-price-3235" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-3235">6,31 Lei</s>
										<span class="text-main -g-product-box-final-price-3235">5,36 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-3235 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=3235'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-92 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;60.08&quot;,&quot;Lei_final_price&quot;:&quot;60.08&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;11.69&quot;,&quot;Euro_final_price&quot;:&quot;11.69&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="92">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/parakill-5-ml-100-picaturi.html" data-pageid="79" class="image _productMainUrl_92  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/parakill-5-ml-100-picaturi-323-500x500.jpg-92-6694.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/parakill-5-ml-100-picaturi-323-500x500.jpg-92-6694.jpg" loading="lazy" alt="Hrana Uscata Pisici - Parakill 5 ml (100 picaturi)" title="Parakill 5 ml (100 picaturi)" class="img-responsive listImage _productMainImage_92" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-92">
																			
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-92">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/romvac" class="brand ">Romvac</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/parakill-5-ml-100-picaturi.html" data-pageid="79" class="title _productUrl_92 " data-block="ListingName">Parakill 5 ml (100 picaturi)</a></h2>
																					<div class="price  -g-list-price-92" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-92"></s>
										<span class="text-main -g-product-box-final-price-92">60,08 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-92 hide"></span>
									
																																</div>
										
									<div class="rating">
						<div class="total-rate">
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
															<span class="fullRate" style="width:80%;">
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
								</span>
													</div>
													<span class="-g-listing-review-count "><b>(9)</b></span>
											</div>
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=92'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-1697 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;206.35&quot;,&quot;Lei_final_price&quot;:&quot;191.90&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;40.15&quot;,&quot;Euro_final_price&quot;:&quot;37.34&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="1697">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/equilibrio-cats-adult-pisici-castrate-7-5-kg.html" data-pageid="79" class="image _productMainUrl_1697  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/taste-of-the-wild-lowland-creek-feline-6-6-kg-copie-1697-3701.png" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/taste-of-the-wild-lowland-creek-feline-6-6-kg-copie-1697-3701.png" loading="lazy" alt="Hrana Uscata Pisici - Equilibrio Cats Adult pisici castrate, 7.5 kg" title="Equilibrio Cats Adult pisici castrate, 7.5 kg" class="img-responsive listImage _productMainImage_1697" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-1697">
																					<span class="icon discount bg-main -g-icon-discount-1697">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-1697">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/equilibrio" class="brand ">Equilibrio</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/equilibrio-cats-adult-pisici-castrate-7-5-kg.html" data-pageid="79" class="title _productUrl_1697 " data-block="ListingName">Equilibrio Cats Adult pisici castrate, 7.5 kg</a></h2>
																					<div class="price  -g-list-price-1697" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-1697">206,35 Lei</s>
										<span class="text-main -g-product-box-final-price-1697">191,90 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-1697 hide"></span>
									
																																</div>
										
									<div class="rating">
						<div class="total-rate">
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
															<span class="fullRate" style="width:94%;">
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
								</span>
													</div>
													<span class="-g-listing-review-count "><b>(3)</b></span>
											</div>
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=1697'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-2991 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;7.06&quot;,&quot;Lei_final_price&quot;:&quot;5.51&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;1.37&quot;,&quot;Euro_final_price&quot;:&quot;1.07&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="2991">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g.html" data-pageid="79" class="image _productMainUrl_2991  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g-774082.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g-774082.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin British Shorthair Adult hrana umeda pisica (in sos), 1 x 85 g" title="Royal Canin British Shorthair Adult hrana umeda pisica (in sos), 1 x 85 g" class="img-responsive listImage _productMainImage_2991" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-2991">
																					<span class="icon discount bg-main -g-icon-discount-2991">-22%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-2991">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g.html" data-pageid="79" class="title _productUrl_2991 " data-block="ListingName">Royal Canin British Shorthair Adult hrana umeda pisica (in sos), 1 x 85 g</a></h2>
																					<div class="price  -g-list-price-2991" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-2991">7,06 Lei</s>
										<span class="text-main -g-product-box-final-price-2991">5,51 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-2991 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=2991'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-1505 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;482.62&quot;,&quot;Lei_final_price&quot;:&quot;376.44&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;93.90&quot;,&quot;Euro_final_price&quot;:&quot;73.24&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="1505">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-urinary-care-10-kg.html" data-pageid="79" class="image _productMainUrl_1505  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-urinary-care-10-kg-745160.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-urinary-care-10-kg-745160.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Urinary Care, 10 kg" title="Royal Canin Urinary Care, 10 kg" class="img-responsive listImage _productMainImage_1505" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-1505">
																					<span class="icon discount bg-main -g-icon-discount-1505">-22%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-1505">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-urinary-care-10-kg.html" data-pageid="79" class="title _productUrl_1505 " data-block="ListingName">Royal Canin Urinary Care, 10 kg</a></h2>
																					<div class="price  -g-list-price-1505" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-1505">482,62 Lei</s>
										<span class="text-main -g-product-box-final-price-1505">376,44 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-1505 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=1505'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-1483 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;118.33&quot;,&quot;Lei_final_price&quot;:&quot;110.05&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;23.02&quot;,&quot;Euro_final_price&quot;:&quot;21.41&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="1483">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-exigent-savour-2-kg.html" data-pageid="79" class="image _productMainUrl_1483  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-exigent-savour-400-g-copie-1483-3971.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-exigent-savour-400-g-copie-1483-3971.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Exigent Savour, 2 kg" title="Royal Canin Exigent Savour, 2 kg" class="img-responsive listImage _productMainImage_1483" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-1483">
																					<span class="icon discount bg-main -g-icon-discount-1483">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-1483">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-exigent-savour-2-kg.html" data-pageid="79" class="title _productUrl_1483 " data-block="ListingName">Royal Canin Exigent Savour, 2 kg</a></h2>
																					<div class="price  -g-list-price-1483" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-1483">118,33 Lei</s>
										<span class="text-main -g-product-box-final-price-1483">110,05 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-1483 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=1483'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-3788 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;8.04&quot;,&quot;Lei_final_price&quot;:&quot;8.04&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;1.56&quot;,&quot;Euro_final_price&quot;:&quot;1.56&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="3788">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/cherie-adult-urinary-cat-pui-in-sos-de-dovleac.html" data-pageid="79" class="image _productMainUrl_3788  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/cherie-adult-urinary-cat-ton-cu-morcovi-in-sos-copie-176413.png" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/cherie-adult-urinary-cat-ton-cu-morcovi-in-sos-copie-176413.png" loading="lazy" alt="Hrana Uscata Pisici - Cherie Adult Urinary Cat Pui in Sos de Dovleac" title="Cherie Adult Urinary Cat Pui in Sos de Dovleac" class="img-responsive listImage _productMainImage_3788" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-3788">
																			
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-3788">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/cherie" class="brand ">Cherie</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/cherie-adult-urinary-cat-pui-in-sos-de-dovleac.html" data-pageid="79" class="title _productUrl_3788 " data-block="ListingName">Cherie Adult Urinary Cat Pui in Sos de Dovleac 80 g</a></h2>
																					<div class="price  -g-list-price-3788" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-3788"></s>
										<span class="text-main -g-product-box-final-price-3788">8,04 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-3788 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=3788'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-5418 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;7.90&quot;,&quot;Lei_final_price&quot;:&quot;7.35&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;1.54&quot;,&quot;Euro_final_price&quot;:&quot;1.43&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="5418">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/hrana-uscata-completa-pentru-pisici-adulte-zaza-peste-1-kg.html" data-pageid="79" class="image _productMainUrl_5418  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/hrana-uscata-completa-pentru-pisici-adulte-zaza-vita-1-kg-copie-106083.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/hrana-uscata-completa-pentru-pisici-adulte-zaza-vita-1-kg-copie-106083.jpg" loading="lazy" alt="Hrana Uscata Pisici - Hrana Uscata Completa pentru Pisici adulte, Zaza, Peste, 1 kg" title="Hrana Uscata Completa pentru Pisici adulte, Zaza, Peste, 1 kg" class="img-responsive listImage _productMainImage_5418" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-5418">
																					<span class="icon discount bg-main -g-icon-discount-5418">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-5418">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/zaza" class="brand ">Zaza</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/hrana-uscata-completa-pentru-pisici-adulte-zaza-peste-1-kg.html" data-pageid="79" class="title _productUrl_5418 " data-block="ListingName">Hrana Uscata Completa pentru Pisici adulte, Zaza, Peste, 1 kg</a></h2>
																					<div class="price  -g-list-price-5418" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-5418">7,90 Lei</s>
										<span class="text-main -g-product-box-final-price-5418">7,35 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-5418 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=5418'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-315 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;115.99&quot;,&quot;Lei_final_price&quot;:&quot;107.87&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;22.57&quot;,&quot;Euro_final_price&quot;:&quot;20.99&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="315">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-2-kg.html" data-pageid="79" class="image _productMainUrl_315  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canin-Sensible.jpg-314-7657.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canin-Sensible.jpg-314-7657.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Sensible 33, 2 KG" title="Royal Canin Sensible 33, 2 KG" class="img-responsive listImage _productMainImage_315" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-315">
																					<span class="icon discount bg-main -g-icon-discount-315">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-315">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-2-kg.html" data-pageid="79" class="title _productUrl_315 " data-block="ListingName">Royal Canin Sensible 33, 2 KG</a></h2>
																					<div class="price  -g-list-price-315" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-315">115,99 Lei</s>
										<span class="text-main -g-product-box-final-price-315">107,87 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-315 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=315'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-323 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;392.37&quot;,&quot;Lei_final_price&quot;:&quot;364.90&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;76.34&quot;,&quot;Euro_final_price&quot;:&quot;71.00&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="323">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-10-kg.html" data-pageid="79" class="image _productMainUrl_323  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canin-Sensible.jpg-314-7657.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canin-Sensible.jpg-314-7657.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Sensible 33, 10 KG" title="Royal Canin Sensible 33, 10 KG" class="img-responsive listImage _productMainImage_323" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-323">
																					<span class="icon discount bg-main -g-icon-discount-323">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-323">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-10-kg.html" data-pageid="79" class="title _productUrl_323 " data-block="ListingName">Royal Canin Sensible 33, 10 KG</a></h2>
																					<div class="price  -g-list-price-323" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-323">392,37 Lei</s>
										<span class="text-main -g-product-box-final-price-323">364,90 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-323 hide"></span>
									
																																</div>
										
									<div class="rating">
						<div class="total-rate">
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
							<i class="fa fa-star" aria-hidden="true"></i>
															<span class="fullRate" style="width:100%;">
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
									<i class="fa fa-star" aria-hidden="true"></i>
								</span>
													</div>
													<span class="-g-listing-review-count "><b>(2)</b></span>
											</div>
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=323'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-2977 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;32.56&quot;,&quot;Lei_final_price&quot;:&quot;30.28&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;6.33&quot;,&quot;Euro_final_price&quot;:&quot;5.89&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="2977">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g.html" data-pageid="79" class="image _productMainUrl_2977  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g-492999.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g-492999.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Dental Care Adult hrana uscata pisica, reducerea formarii tartrului, 400 g" title="Royal Canin Dental Care Adult hrana uscata pisica, reducerea formarii tartrului, 400 g" class="img-responsive listImage _productMainImage_2977" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-2977">
																					<span class="icon discount bg-main -g-icon-discount-2977">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-2977">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g.html" data-pageid="79" class="title _productUrl_2977 " data-block="ListingName">Royal Canin Dental Care Adult hrana uscata pisica, reducerea formarii tartrului, 400 g</a></h2>
																					<div class="price  -g-list-price-2977" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-2977">32,56 Lei</s>
										<span class="text-main -g-product-box-final-price-2977">30,28 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-2977 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=2977'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-2988 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;95.63&quot;,&quot;Lei_final_price&quot;:&quot;88.94&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;18.61&quot;,&quot;Euro_final_price&quot;:&quot;17.30&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="2988">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg.html" data-pageid="79" class="image _productMainUrl_2988  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg-735686.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg-735686.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Sterilised 7+ hrana uscata pisica sterilizata, 1.5 kg" title="Royal Canin Sterilised 7+ hrana uscata pisica sterilizata, 1.5 kg" class="img-responsive listImage _productMainImage_2988" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-2988">
																					<span class="icon discount bg-main -g-icon-discount-2988">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-2988">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg.html" data-pageid="79" class="title _productUrl_2988 " data-block="ListingName">Royal Canin Sterilised 7+ hrana uscata pisica sterilizata, 1.5 kg</a></h2>
																					<div class="price  -g-list-price-2988" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-2988">95,63 Lei</s>
										<span class="text-main -g-product-box-final-price-2988">88,94 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-2988 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=2988'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
					

<div class="product-box  center col-md-4 col-xs-6 dataProductId __GomagListingProductBox -g-product-box-3002 -g-product-box-ajax-complete" data-gomag="{&quot;Lei_price&quot;:&quot;7.69&quot;,&quot;Lei_final_price&quot;:&quot;7.15&quot;,&quot;Lei&quot;:&quot;Lei&quot;,&quot;Lei_vat&quot;:&quot;&quot;,&quot;Euro_price&quot;:&quot;1.50&quot;,&quot;Euro_final_price&quot;:&quot;1.39&quot;,&quot;Euro&quot;:&quot;Euro&quot;,&quot;Euro_vat&quot;:&quot;&quot;}" data-block-name="ListingName" data-product-id="3002">
		<div class="box-holder">
					<div class="image-holder">
						<a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g.html" data-pageid="79" class="image _productMainUrl_3002  ">
					
													<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g-783667.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g-783667.jpg" loading="lazy" alt="Hrana Uscata Pisici - Royal Canin Appetite Control Care, hrana umeda pisici, adult sterilizat, reglarea apetitului, (in sos), 1 x85g" title="Royal Canin Appetite Control Care, hrana umeda pisici, adult sterilizat, reglarea apetitului, (in sos), 1 x85g" class="img-responsive listImage _productMainImage_3002" width="280" height="280">
						
						
									</a>
									<div class="product-icon-box -g-product-icon-box-3002">
																					<span class="icon discount bg-main -g-icon-discount-3002">-7%</span>

													
						
																		</div>
					<div class="product-icon-box bottom -g-product-icon-bottom-box-3002">
						
																		</div>
				
						</div>
			<div class="figcaption list-f" style="height: 166px;">
			
			<div class="top-side-box">

									<a href="https://www.petmax.ro/produse/royal-canin" class="brand ">Royal Canin</a>
				
				
				<h2 style="line-height:initial;" class="title-holder"><a href="https://www.petmax.ro/hrana-uscata-pisici/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g.html" data-pageid="79" class="title _productUrl_3002 " data-block="ListingName">Royal Canin Appetite Control Care, hrana umeda pisici, adult sterilizat, reglarea apetitului, (in sos), 1 x85g</a></h2>
																					<div class="price  -g-list-price-3002" data-block="ListingPrice">
																										<s class="price-full -g-product-box-full-price-3002">7,69 Lei</s>
										<span class="text-main -g-product-box-final-price-3002">7,15 Lei</span>

									
									
									<span class="-g-product-listing-um -g-product-box-um-3002 hide"></span>
									
																																</div>
										
								

			</div>

				<div class="bottom-side-box">
											<div class="stockStatus">
																								<span class="stock-status available">
										<i class="fa fa-check-circle-o" aria-hidden="true"></i>
																				In stoc
									</span>
																												</div>
					
					
						<a href="#" class="details-button quick-order-btn -g-no-url" onclick="$.Gomag.openDefaultPopup('.quick-order-btn', {iframe : {css : {width : '800px'}}, src: 'https://www.petmax.ro/cart-add?product=3002'});"><i class="fa fa-search"></i>detalii</a>
					
										
				</div>

						</div>
					</div>
	</div>
		

					
																				</div>

									
						<div class="pagination pg-categ col-lg-12 col-sm-9 pull-right categoryPagination">

							<ol class="fr">
								
																
																			<li><a href="https://www.petmax.ro/hrana-uscata-pisici" class="active left buttonPag">1</a>	</li>
									
								
																			<li><a href="https://www.petmax.ro/hrana-uscata-pisici?p=1" class=" left buttonPag">2</a>	</li>
									
								
																			<li><a href="https://www.petmax.ro/hrana-uscata-pisici?p=2" class=" left buttonPag">3</a>	</li>
									
								
																	<li>...</li>
								
																	<li><a href="https://www.petmax.ro/hrana-uscata-pisici?p=15" class="left buttonPag  ">16</a></li>

																									<li><a href="https://www.petmax.ro/hrana-uscata-pisici?p=1"><i class="fa fa-chevron-right"></i></a></li>
															</ol>
						</div>
												</div>

			

			<div class="clear"></div>
			
			
									<div class="catDesc" style="display: block;">
						<h1 style="margin:12pt 0cm 3pt"><span style="font-size:16pt"><span style="line-height:107%"><span style="break-after:avoid"><span calibri="" light="" style="font-family:">Descopera cea mai buna hrana uscata pentru pisici</span></span></span></span></h1>
<span style="font-size:11pt"><span style="line-height:107%"><span calibri="" style="font-family:"><em>Felina </em>ta are nevoie de cele mai bune produse alimentare pentru a se mentine sanatoasa. Pisicile sunt animale carnivore si au nevoie de alimente potrivite in acest sens, deoarece stomacul lor nu poate digera corect fibrele. Acesta este si motivul pentru care recomandam <b>hrana uscata pentru pisici, </b>de buna calitate, pe care o poti gasi in magazinul nostru online. Colaboram cu cei mai importanti producatori de mancare pentru pisici astfel incat sa iti putem oferi cele mai bune produse pentru felinele din viata ta!</span></span></span>

<h2 style="margin:12pt 0cm 3pt"><span style="font-size:14pt"><span style="line-height:107%"><span style="break-after:avoid"><span calibri="" light="" style="font-family:"><span style="font-style:italic">Ce&nbsp;beneficii iti aduce acest tip de alimentatie?</span></span></span></span></span></h2>
<span style="font-size:11pt"><span style="line-height:107%"><span calibri="" style="font-family:">Principalul beneficiu al alimentelor uscate este ca acestea sunt convenabile pentru proprietar – hrana uscata pentru pisici este usor de masurat, usor de administrat si usor de depozitat. Deoarece alimentele uscate au o umiditate foarte scazuta, pot fi lasate afara pisicilor pentru ca ele sa manance ori de cate ori simt nevoia.</span></span></span><br>
<span style="font-size:11pt"><span style="line-height:107%"><span calibri="" style="font-family:">Daca pisica ta este foarte agitata in mod normal sau daca este o mama care alapteaza, in cazul in care cerintele energetice ale productiei de lapte sunt foarte mari si ii este dificil sa manance suficient, o dieta care include alimente uscate este o alegere buna. In mod ideal, aceasta dieta ar trebui sa includa toate elementele nutritive de care pisica are nevoie. In magazinul nostru online vei gasi hrana deshidratata pentru pisici<b> </b>de la cei mai importanti producatori, astfel incat sa te asiguri ca poti oferi animalului tau de companie cea mai buna alimentatie.</span></span></span>

<h3 style="margin:12pt 0cm 3pt"><span style="font-size:13pt"><span style="line-height:107%"><span style="break-after:avoid"><span calibri="" light="" style="font-family:">In petshop-ul nostru ai hrana uscata pentru pisici pentru toate rasele feline</span></span></span></span></h3>
<span style="font-size:11pt"><span style="line-height:107%"><span calibri="" style="font-family:">Toate rasele de pisici pot consuma <b>mancarea uscata. </b>Hrana deshidratata ofera si beneficii dentare, in functie de alimentele uscate alese. Beneficiile pentru sanatatea dentara din consumul unor alimente uscate cu formula dentara sunt derivate in doua moduri:</span></span></span><br>
<span style="font-size:11pt"><span style="line-height:107%"><span calibri="" style="font-family:">- Prin actiunea mecanica a mestecarii alimentelor deshidratate. Pentru a obtine efectul deplin in acest sens, biscuitii sau crochetele trebuie sa fie special concepute pentru a avea actiunea de frecare / abraziva dorita.</span></span></span><br>
<span style="font-size:11pt"><span style="line-height:107%"><span calibri="" style="font-family:">- Anumite substante chimice pot fi adaugate la formula standard de mancare pentru a reduce acumularea de tartru pe dinti.</span></span></span><br>
<span style="font-size:11pt"><span style="line-height:107%"><span calibri="" style="font-family:">Chiar si unele pisici cu varsta de pana la 18 luni pot prezenta semne de boala dentara. De aceea, este important sa alegi inca de la inceputul vietii sale, cea mai buna hrana cu un continut redus de apa pentru pisica ta. Consumand o hrana sanatoasa, pisica se va bucura de o dantura puternica si curata, fara probleme gingivale sau alte afectiuni dentare.</span></span></span>

<h3 style="margin:12pt 0cm 3pt"><span style="font-size:13pt"><span style="line-height:107%"><span style="break-after:avoid"><span calibri="" light="" style="font-family:">Nu uita de cele mai fresh promotii online!</span></span></span></span></h3>
<span style="font-size:11pt"><span style="line-height:107%"><span calibri="" style="font-family:">Pisicile sunt animale sensibile care au nevoie de o alimentatie potrivita pentru a ramane sanatoase. In sensul acesta te asteptam cu preturi avantajoase la hrana uscata pentru pisici,<b> </b>astfel incat sa poti oferi mereu cea mai buna hrana felinei tale, fara sa ii pui sanatatea in pericol si fara sa iti faci griji cu privire la cheltuieli. Iti oferim produse la promotie<b> </b>din toate sortimentele si pentru toate varstele, deoarece o alimentatie sanatoasa la pisici incepe ca si in cazul omului, inca din copilarie. Cumpara acum mancare uscata pentru pisici si bucura-te alaturi de pisica ta de toate avantajele unor produse alimentare de calitate.</span></span></span>
					</div>
				
				
			
					</div>

	</div>



<div class="container-h container-bg clearfix gomagComponent -g-component-id-2387 " data-gomag-component="1">
	<div class="carousel-slide">
		<style>
			.carousel-slide .review-carousel .owl-wrapper,
			.carousel-slide .review-carousel .owl-item{display:block!important;}
			.carousel-slide .review-carousel .review-box .image{display:block;}
			.carousel-slide .review-carousel .review-box .image img{object-fit: contain;height:250px;margin:0 auto 10px;border-radius: 3px;}
			.carousel-slide .review-carousel .review-box-holder{max-width:360px;margin: 0 auto;padding: 0 7px;}
			.carousel-slide .review-carousel .review-box .title-rev{font-weight:600;font-size: 14px;text-overflow: ellipsis;white-space: nowrap;overflow: hidden;margin-bottom:5px;}
			.carousel-slide .review-carousel .review-box .rating{display:inline-block;margin-right:5px;}
			.carousel-slide .review-carousel .review-box .-g-product-review-aquisition{color: #009900;display:inline-block;}
			.carousel-slide .review-carousel .review-box .review-content{font-size: 13px;overflow: hidden;max-height: 55px;display: -webkit-box;-webkit-line-clamp: 3;-webkit-box-orient: vertical;}
			@media screen and (max-width:480px) {
				.carousel-slide .review-carousel .review-box .image img{max-height:250px;}
			}
		</style>

		<div class="holder">
			<div class="title-carousel">
				
				<hr>
			</div>

			<div class="carousel review-carousel slide-item-4 owl-carousel owl-theme" id="reviews_03349" style="opacity: 1; display: block;">
				
	<div class="owl-wrapper-outer"><div class="owl-wrapper" style="width: 5140px; left: 0px; display: block; transition: all; transform: translate3d(0px, 0px, 0px);"><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/litiera-acoperita-pentru-pisici-mpb-romeo-cu-filtru-lila-57x39x41-h-cm.html" rel="nofollow" title="Litiera acoperita pentru pisici MPB Romeo cu filtru lila 57x39x41(h)cm">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/litiera-acoperita-pentru-pisici-mpb-romeo-cu-filtru-verde-57x39x41-h-cm-copie-030991.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/litiera-acoperita-pentru-pisici-mpb-romeo-cu-filtru-verde-57x39x41-h-cm-copie-030991.jpg" class="img-responsive lazyloaded" alt="Litiera acoperita pentru pisici MPB Romeo cu filtru lila 57x39x41(h)cm" title="Litiera acoperita pentru pisici MPB Romeo cu filtru lila 57x39x41(h)cm">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/litiera-acoperita-pentru-pisici-mpb-romeo-cu-filtru-lila-57x39x41-h-cm.html" title="Litiera acoperita pentru pisici MPB Romeo cu filtru lila 57x39x41(h)cm">Litiera acoperita pentru pisici MPB Romeo cu filtru lila 57x39x41(h)cm</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 80%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Domnița Maria,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content">Este o literă frumoasă, modernă și nu ocupă prea mult spațiu...... sunt mulțumită de ea! Dar, ce trebuie să știți este că fiind mai lungă, vă trebuie o lopățică mai mare pentru a curăța litiera. Se găsesc astfel de lopățele.... ...</div>
			</div>
		</div>
	</div></div><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/hrana-uscata-pentru-caini-dog-food-miel-orez-10-kg.html" rel="nofollow" title="Hrana Uscata pentru caini Dog Food Miel &amp; Orez 10 Kg">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/hrana-uscata-pentru-caini-araton-dog-adult-salmon-15-kg-copie-847690.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/hrana-uscata-pentru-caini-araton-dog-adult-salmon-15-kg-copie-847690.jpg" class="img-responsive lazyloaded" alt="Hrana Uscata pentru caini Dog Food Miel &amp; Orez 10 Kg" title="Hrana Uscata pentru caini Dog Food Miel &amp; Orez 10 Kg">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/hrana-uscata-pentru-caini-dog-food-miel-orez-10-kg.html" title="Hrana Uscata pentru caini Dog Food Miel &amp; Orez 10 Kg">Hrana Uscata pentru caini Dog Food Miel &amp; Orez 10 Kg</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 100%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Denisa,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content">Excelentă !</div>
			</div>
		</div>
	</div></div><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/advance-dog-atopic-medium-maxi-pastrav-12-kg.html" rel="nofollow" title="Advance Dog Atopic medium-maxi - pastrav 12 kg">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/12-kg_dieta-atopic-medium-maxi_dog.jpg-22-8443.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/12-kg_dieta-atopic-medium-maxi_dog.jpg-22-8443.jpg" class="img-responsive lazyloaded" alt="Advance Dog Atopic medium-maxi - pastrav 12 kg" title="Advance Dog Atopic medium-maxi - pastrav 12 kg">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/advance-dog-atopic-medium-maxi-pastrav-12-kg.html" title="Advance Dog Atopic medium-maxi - pastrav 12 kg">Advance Dog Atopic medium-maxi - pastrav 12 kg</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 100%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Marcel Muresan,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content"></div>
			</div>
		</div>
	</div></div><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/wejoint-plus-medium-breeds-120-tablete.html" rel="nofollow" title="WeJoint Plus Medium Breeds, 120 tablete">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/wejoint-plus-large-breeds-120-tablete-copie-688-53264705.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/wejoint-plus-large-breeds-120-tablete-copie-688-53264705.jpg" class="img-responsive lazyloaded" alt="WeJoint Plus Medium Breeds, 120 tablete" title="WeJoint Plus Medium Breeds, 120 tablete">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/wejoint-plus-medium-breeds-120-tablete.html" title="WeJoint Plus Medium Breeds, 120 tablete">WeJoint Plus Medium Breeds, 120 tablete</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 100%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Viorel Enachioaie,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content">Serviciu foarte bun. Recomand.</div>
			</div>
		</div>
	</div></div><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/amflee-combo-pisica-si-dihor-50-mg-x-3-pipete-2411.html" rel="nofollow" title="PestiGon Combo Cat 50 mg/60 mg x 3 pipete">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/pestigon-combo-cat-50-mg-60-mg-x-3-pipete-2411-7605.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/pestigon-combo-cat-50-mg-60-mg-x-3-pipete-2411-7605.jpg" class="img-responsive lazyloaded" alt="PestiGon Combo Cat 50 mg/60 mg x 3 pipete" title="PestiGon Combo Cat 50 mg/60 mg x 3 pipete">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/amflee-combo-pisica-si-dihor-50-mg-x-3-pipete-2411.html" title="PestiGon Combo Cat 50 mg/60 mg x 3 pipete">PestiGon Combo Cat 50 mg/60 mg x 3 pipete</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 100%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Elena,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content">Produs bun si la pret bun!</div>
			</div>
		</div>
	</div></div><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/prazimec-d-mvt-4-comprimate.html" rel="nofollow" title="Prazimec-D MVT, 4 comprimate">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/prazimec_d_4_comprimate.jpg-600-8202.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/prazimec_d_4_comprimate.jpg-600-8202.jpg" class="img-responsive lazyloaded" alt="Prazimec-D MVT, 4 comprimate" title="Prazimec-D MVT, 4 comprimate">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/prazimec-d-mvt-4-comprimate.html" title="Prazimec-D MVT, 4 comprimate">Prazimec-D MVT, 4 comprimate</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 100%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Aurelia Dinu,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content">Am cumpărat în mai multe rânduri,are efect singur pentru paraziții externi cel puțin pt o lună este eficient,așa cum scrie in prospect.Pentru paraziții interni nu știu.dar sigur își face efectul.Este  convenabil la preț,mai ales că am un...</div>
			</div>
		</div>
	</div></div><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/litiera-acoperita-pentru-pisici-mpb-romeo-cu-filtru-albastru-deschis-57x39x41-h-cm.html" rel="nofollow" title="Litiera acoperita pentru pisici MPB Romeo cu filtru albastru deschis 57x39x41(h)cm">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/litiera-acoperita-pentru-pisici-mpb-romeo-cu-filtru-lila-57x39x41-h-cm-copie-059177.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/litiera-acoperita-pentru-pisici-mpb-romeo-cu-filtru-lila-57x39x41-h-cm-copie-059177.jpg" class="img-responsive lazyloaded" alt="Litiera acoperita pentru pisici MPB Romeo cu filtru albastru deschis 57x39x41(h)cm" title="Litiera acoperita pentru pisici MPB Romeo cu filtru albastru deschis 57x39x41(h)cm">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/litiera-acoperita-pentru-pisici-mpb-romeo-cu-filtru-albastru-deschis-57x39x41-h-cm.html" title="Litiera acoperita pentru pisici MPB Romeo cu filtru albastru deschis 57x39x41(h)cm">Litiera acoperita pentru pisici MPB Romeo cu filtru albastru deschis 57x39x41(h)cm</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 100%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Oana Suba,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content">Încăpătoare, frumoasă. Recomand achiziționarea acestei litiere.</div>
			</div>
		</div>
	</div></div><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/acana-wild-prairie-pisici-cat-4-5-kg.html" rel="nofollow" title="Acana Wild Prairie Pisici – Cat 4.5 Kg">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/acana-wild-prairie-pisici-cat-5-4-kg-734-7043.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/acana-wild-prairie-pisici-cat-5-4-kg-734-7043.jpg" class="img-responsive lazyloaded" alt="Acana Wild Prairie Pisici – Cat 4.5 Kg" title="Acana Wild Prairie Pisici – Cat 4.5 Kg">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/acana-wild-prairie-pisici-cat-4-5-kg.html" title="Acana Wild Prairie Pisici – Cat 4.5 Kg">Acana Wild Prairie Pisici – Cat 4.5 Kg</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 100%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Suzana Rosca,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content">Am o pisica cu FIV care se simte foarte bine cu gama Acana. Nici restul pisicilor din casa nu mai vor sa manance altceva, au toate blana frumoasa si lucioasa. Recomand!</div>
			</div>
		</div>
	</div></div><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/petway-artro-strong-100-tablete.html" rel="nofollow" title="Petway artro strong - 100 tablete">
			<img src="data:image/svg+xml,%3Csvg%20viewBox='0%200%20250%20250'%20xmlns='http://www.w3.org/2000/svg'%3E%3Crect%20fill='%23ffffff'%20fill-opacity='0'%20width='100%25'%20height='100%25'%20/%3E%3C/svg%3E" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/petway-artro-strong-tablete-120-30-bonus-855421.png" class="img-responsive lazyload" alt="Petway artro strong - 100 tablete" title="Petway artro strong - 100 tablete">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/petway-artro-strong-100-tablete.html" title="Petway artro strong - 100 tablete">Petway artro strong - 100 tablete</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 100%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Raluca Calimachi,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content">Foarte bun</div>
			</div>
		</div>
	</div></div><div class="owl-item" style="width: 257px;"><div class="review-box">
		<a class="image" href="https://www.petmax.ro/royal-canin-wet-urinary-so-cat-1-plic-x-85g.html" rel="nofollow" title="Royal Canin Wet Urinary SO Cat, 1 plic x 85g">
			<img src="data:image/svg+xml,%3Csvg%20viewBox='0%200%20250%20250'%20xmlns='http://www.w3.org/2000/svg'%3E%3Crect%20fill='%23ffffff'%20fill-opacity='0'%20width='100%25'%20height='100%25'%20/%3E%3C/svg%3E" data-src="https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-sterilised-loaf-12-plicuri-x-85-g-copie-563-33721268.jpg" class="img-responsive lazyload" alt="Royal Canin Wet Urinary SO Cat, 1 plic x 85g" title="Royal Canin Wet Urinary SO Cat, 1 plic x 85g">
		</a>
		<div class="review-box-holder">
			<div class="review-box-top">
				<p class="title-rev"><a href="https://www.petmax.ro/royal-canin-wet-urinary-so-cat-1-plic-x-85g.html" title="Royal Canin Wet Urinary SO Cat, 1 plic x 85g">Royal Canin Wet Urinary SO Cat, 1 plic x 85g</a></p>
				<div class="rating">
					<div class="total-rate">
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
						<i class="fa fa-star" aria-hidden="true"></i>
													<span class="fullRate" style="width: 100%;">
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
								<i class="fa fa-star" aria-hidden="true"></i>
							</span>
											</div>
				</div>
									<span class="-g-product-review-aquisition" style="">Achizitie verificata</span>
							</div>
			<div class="review-box-bottom" style="margin-top: 10px;">
				<p class="comment-author" style="font-weight:600;margin-bottom:5px;">
					Ileana Ivascu,
					<time>Acum 1 saptamana</time>
				</p>
				<span class="title">
					
				</span>
				<div class="review-content">Foarte multumita de produs si de promptitudinea la livrare</div>
			</div>
		</div>
	</div></div></div></div>
	
	
	
	
	
	
	
	
	
			<div class="owl-controls clickable"><div class="owl-pagination"><div class="owl-page active"><span class=""></span></div><div class="owl-page"><span class=""></span></div><div class="owl-page"><span class=""></span></div><div class="owl-page"><span class=""></span></div></div><div class="owl-buttons"><div class="owl-prev"><i class="fa fa-angle-left"></i></div><div class="owl-next"><i class="fa fa-angle-right"></i></div></div></div></div>
		</div>
	</div>
</div>

	<div class="wordpress-articles-h container-h gomagComponent container-bg   -g-component-id-2388" id="" data-gomag-component="">
		<div class="carousel-slide">
			<div class="holder">
				<div class="title-carousel">
					

	<div class="container-bg   ">
				<style>
			.titleComponent h1{font-size: 30px;margin-bottom:20px; padding-bottom: 10px;}
			.titleComponent h2{font-size: 25px;margin-bottom:15px;}
			.titleComponent h2 a{text-decoration: none;}
		</style>
				<h1 class="title" style="">
							<a href="https://www.petmax.ro/blog" class="">
									Postari Blog
							</a>
					</h1>
	</div>
					<hr>
				</div>
				<div class="slide-general-3 owl-carousel owl-theme" id="blog-posts-" style="opacity: 1; display: block;">
											
<div class="owl-wrapper-outer"><div class="owl-wrapper" style="width: 9624px; left: 0px; display: block; transition: all; transform: translate3d(0px, 0px, 0px);"><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/probleme-comportament-pisica.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/pisica-comportament-probleme.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/pisica-comportament-probleme.jpg" loading="lazy" class="img-responsive" title="Probleme de comportament? Înțelege „limbajul pisicii”: află ce vrea să îți spună felina ta" alt="Probleme de comportament? Înțelege „limbajul pisicii”: află ce vrea să îți spună felina ta">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/probleme-comportament-pisica.html" target="_blank">Probleme de comportament? Înțelege „limbajul pisicii”: află ce vrea să îți spună felina ta</a>
		</h4>

		<div class="-g-post-slide-content">
							Pisicile sunt ființe fascinante, elegante și misterioase. Mulți stăpâni de pisici spun că   își iubesc companionul „cu personalitate”  , dar uneori acest „mister” devine o provocare: pisica zgârie mobila, refuză să folosească litiera, dă din coadă nervos sau pare că miaună fără motiv.     În  realitate , toate aceste gesturi fac parte...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/probleme-comportament-pisica.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/labrador-retriever-sfaturi-pareri.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/window-with-curtain-video-centric-house-interior-animated-virtual-background-24.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/window-with-curtain-video-centric-house-interior-animated-virtual-background-24.jpg" loading="lazy" class="img-responsive" title="Labrador Retriever – unul dintre cei mai iubiți câini din lume" alt="Labrador Retriever – unul dintre cei mai iubiți câini din lume">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/labrador-retriever-sfaturi-pareri.html" target="_blank">Labrador Retriever – unul dintre cei mai iubiți câini din lume</a>
		</h4>

		<div class="-g-post-slide-content">
							De la Labrador la vedeta lumii: povestea unei rase iubite   Rasa de caini Labrador Retriever este una dintre cele mai populare si iubite rase de caini din lume, iar istoria sa are radacini adanci in regiunea Labrador din Canada.        Labradorul nu este numai o denumire, ci si locul sau de origine. Acesti caini au fost initial crescuti de pescarii din Newfoundland, pentru a-i ajuta in muncile lor zilnice. Labradorii erau folositi pentru a trage plasele...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/labrador-retriever-sfaturi-pareri.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/viata-unui-greyhound-ogar-englez-sfaturi.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/window-with-curtain-video-centric-house-interior-animated-virtual-background-16.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/window-with-curtain-video-centric-house-interior-animated-virtual-background-16.jpg" loading="lazy" class="img-responsive" title="Cum este viața cu un Greyhound? Ghid complet pentru viitorii stăpâni" alt="Cum este viața cu un Greyhound? Ghid complet pentru viitorii stăpâni">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/viata-unui-greyhound-ogar-englez-sfaturi.html" target="_blank">Cum este viața cu un Greyhound? Ghid complet pentru viitorii stăpâni</a>
		</h4>

		<div class="-g-post-slide-content">
							Poveștile Greyhoundului: o rasă cu mii de ani de istorie  Rasa Greyhound  are o istorie indelungata, fiind una dintre cele mai vechi rase de caini, cu origini care pot fi urmarite pana in Egiptul Antic, unde apar reprezentari ale unor caini asemanatori pe fresce datand de peste 4.000 de ani. A fost apreciat pentru viteza, eleganta si abilitatea sa de a vana prada cu vederea, nu cu mirosul, ceea ce il face un sighthound.        Greyhoundul...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/viata-unui-greyhound-ogar-englez-sfaturi.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/doberman-caine-de-paza-articol-informativ.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/yellow-geometric-construction-facebook-cover.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/yellow-geometric-construction-facebook-cover.jpg" loading="lazy" class="img-responsive" title="Doberman – câinele de pază care cucerește prin devotament" alt="Doberman – câinele de pază care cucerește prin devotament">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/doberman-caine-de-paza-articol-informativ.html" target="_blank">Doberman – câinele de pază care cucerește prin devotament</a>
		</h4>

		<div class="-g-post-slide-content">
							Pe blogul PetMax vorbim despre rase de câini uimitoare — iar astăzi aducem în prim-plan Dobermanul!   Dobermanul  — un nume care inspiră eleganță, loialitate și forță atletică. Creat în secolul al XIX-lea în Germania de Karl Friedrich Louis Dobermann, un colector de impozite ce voia un companion curajos în misiunile sale de serviciu, acest câine a fost modelat pentru...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/doberman-caine-de-paza-articol-informativ.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/dieta-sanatoasa-caini-sfaturi.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/dinti-igiena-veterinar.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/dinti-igiena-veterinar.jpg" loading="lazy" class="img-responsive" title="Cum influențează dieta sănătatea dentară a câinelui — și ce articole de igienă orală nu trebuie să îi lipsească" alt="Cum influențează dieta sănătatea dentară a câinelui — și ce articole de igienă orală nu trebuie să îi lipsească">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/dieta-sanatoasa-caini-sfaturi.html" target="_blank">Cum influențează dieta sănătatea dentară a câinelui — și ce articole de igienă orală nu trebuie să îi lipsească</a>
		</h4>

		<div class="-g-post-slide-content">
							Importanța sănătății dentare la câini       Sănătatea dentară este un pilon esențial al bunăstării generale a câinelui. Probleme precum plăcile bacteriene, tartrul, gingivita și boala parodontală pot duce nu doar la disconfort și durere, ci și la complicații serioase — de la pierderea dinților, până la infecții care pot afecta inima,...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/dieta-sanatoasa-caini-sfaturi.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/ciobanesc-mioritic-sfaturi-istoric-carpati.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/untitled-design-2.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/untitled-design-2.jpg" loading="lazy" class="img-responsive" title="Ciobănescul Mioritic: Gigantul Blând al Carpaților" alt="Ciobănescul Mioritic: Gigantul Blând al Carpaților">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/ciobanesc-mioritic-sfaturi-istoric-carpati.html" target="_blank">Ciobănescul Mioritic: Gigantul Blând al Carpaților</a>
		</h4>

		<div class="-g-post-slide-content">
							Originar din Munții Carpați,  Ciobănescul Românesc Mioritic   este o rasă autohtonă impresionantă, apreciată pentru puterea fizică, blana abundentă și calmul înnăscut — trăsături ce l-au recomandat de secole drept protector al turmelor și al gospodăriilor.  Dincolo de exteriorul său robust, Mioriticul ascunde un temperament echilibrat: curajos, dar iubitor,...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/ciobanesc-mioritic-sfaturi-istoric-carpati.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/corgi-totul-despre-aceasta-rasa-de-caini.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/corgi.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/corgi.jpg" loading="lazy" class="img-responsive" title="Corgi: un câine mic, dar cu personalitate uriașă" alt="Corgi: un câine mic, dar cu personalitate uriașă">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/corgi-totul-despre-aceasta-rasa-de-caini.html" target="_blank">Corgi: un câine mic, dar cu personalitate uriașă</a>
		</h4>

		<div class="-g-post-slide-content">
							Cum a cucerit Corgi lumea și inima reginei Elisabeta  Rasa Corgi are origini vechi in Tara Galilor, datand din secolul al X-lea. Exista doua varietati principale: Pembroke Welsh Corgi si Cardigan Welsh Corgi. Cardiganul este mai vechi si a fost adus in Tara Galilor de catre celti in urma cu peste 3.000 de ani. Pembroke-ul, mai mic si mai popular, este legat de influentele nordice, posibil adus de vikingi care aveau caini asemanatori spitz-ului....
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/corgi-totul-despre-aceasta-rasa-de-caini.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/101-motive-sa-iubesti-un-dalmatian.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/cremefarben-und-braun-mode-zurck-im-geschft-querformat-banner-2025-08-06t084423-162.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/cremefarben-und-braun-mode-zurck-im-geschft-querformat-banner-2025-08-06t084423-162.jpg" loading="lazy" class="img-responsive" title="Din picturi medievale, pe marile ecrane: Călătoria istorică a Dalmațianului" alt="Din picturi medievale, pe marile ecrane: Călătoria istorică a Dalmațianului">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/101-motive-sa-iubesti-un-dalmatian.html" target="_blank">Din picturi medievale, pe marile ecrane: Călătoria istorică a Dalmațianului</a>
		</h4>

		<div class="-g-post-slide-content">
							Sănătatea în alb și negru: Ce trebuie să știi despre dalmatieni  Cand pomenim de rasa  dalmatian , ne gandim la frumoasa poveste Disney sau il asociem cu masinile de pompieri, fiind cunoscut faptul ca  dalmatianul este  mascota pompierilor (in SUA si alte tari vorbitoare de limba engleza).       Desi este o rasa foarte iubita si apreciata, originile dalmatienilor sunt incerte. Documente din  1374  atesta prezenta stramosilor...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/101-motive-sa-iubesti-un-dalmatian.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/detoxifiere-naturala-caini-pisici.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/detoxifiere-caini-1.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/detoxifiere-caini-1.jpg" loading="lazy" class="img-responsive" title="Detoxifierea naturală a organismului la câini și pisici – mit sau realitate?" alt="Detoxifierea naturală a organismului la câini și pisici – mit sau realitate?">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/detoxifiere-naturala-caini-pisici.html" target="_blank">Detoxifierea naturală a organismului la câini și pisici – mit sau realitate?</a>
		</h4>

		<div class="-g-post-slide-content">
							În ultima vreme, conceptul de „detoxifiere” a devenit tot mai popular, nu doar în rândul oamenilor, ci și în discuțiile despre sănătatea animalelor de companie. Dar ce înseamnă, de fapt, detoxifierea pentru câini și pisici? Este o necesitate reală sau doar un mit alimentat de trendurile de marketing?   Ce este detoxifierea?            Detoxifierea este procesul prin care...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/detoxifiere-naturala-caini-pisici.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/ciobanesc-belgian-prezentare-sfaturi-utile-descriere.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/cremefarben-und-braun-mode-zurck-im-geschft-querformat-banner-99.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/cremefarben-und-braun-mode-zurck-im-geschft-querformat-banner-99.jpg" loading="lazy" class="img-responsive" title="Ciobănescul Belgian: istorie, forță și inteligență într-un singur erou" alt="Ciobănescul Belgian: istorie, forță și inteligență într-un singur erou">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/ciobanesc-belgian-prezentare-sfaturi-utile-descriere.html" target="_blank">Ciobănescul Belgian: istorie, forță și inteligență într-un singur erou</a>
		</h4>

		<div class="-g-post-slide-content">
							Originile unui câine  legendar : Cum a luat naștere Ciobănescul Belgian  Rasa Ciobanesc Belgian isi are originile in Belgia, la sfarsitul secolului al XIX-lea - aceasta este rezultatul selectiei atente a unor caini de turma inteligenti, rezistenti si loiali. In 1891, profesorul Adolphe Reul de la  Scoala de Medicina Veterinara  din Cureghem a organizat o selectie nationala pentru a standardiza acesti caini de tip ciobanesc. El a identificat...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/ciobanesc-belgian-prezentare-sfaturi-utile-descriere.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/basenji-cainele-care-nu-latra-dar-ne-cucereste-inimile.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/cremefarben-und-braun-mode-zurck-im-geschft-querformat-banner-83.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/cremefarben-und-braun-mode-zurck-im-geschft-querformat-banner-83.jpg" loading="lazy" class="img-responsive" title="Basenji – Câinele care nu latră, dar ne cucerește inimile" alt="Basenji – Câinele care nu latră, dar ne cucerește inimile">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/basenji-cainele-care-nu-latra-dar-ne-cucereste-inimile.html" target="_blank">Basenji – Câinele care nu latră, dar ne cucerește inimile</a>
		</h4>

		<div class="-g-post-slide-content">
							O personalitate specială și o eleganță aparte  Un  călător  în timp: istoria fascinantă a Basenjiului   Rasa Basenji are o istorie adanc inradacinata in traditiile si cultura africana, fiind considerata una dintre cele mai vechi rase de caini. Originara din centrul Africii, in special din regiunile din jurul statului Congo, Basenji a fost utilizata de triburile locale, cum ar fi Pygmeii, pentru vanatoare de mica...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/basenji-cainele-care-nu-latra-dar-ne-cucereste-inimile.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div><div class="owl-item" style="width: 401px;"><div class="-g-post-slide">
	
		
		<a class="-g-post-image" href="https://www.petmax.ro/blog/boxer-rasa-de-caini-descopera-de-ce-este-iubita.html">
			<img src="https://gomagcdn.ro/domains/petmax.ro/files/files/cremefarben-und-braun-mode-zurck-im-geschft-querformat-banner-64.jpg" data-src="https://gomagcdn.ro/domains/petmax.ro/files/files/cremefarben-und-braun-mode-zurck-im-geschft-querformat-banner-64.jpg" loading="lazy" class="img-responsive" title="Boxerul: Atletul cu Suflet de Copil - Tot ce trebuie să știi despre una dintre cele mai iubite rase de câini din lume" alt="Boxerul: Atletul cu Suflet de Copil - Tot ce trebuie să știi despre una dintre cele mai iubite rase de câini din lume">
		</a>

		
	<div class="-g-post-slide-holder">
		<h4 class="-g-post-slide-title">
			<a href="https://www.petmax.ro/blog/boxer-rasa-de-caini-descopera-de-ce-este-iubita.html" target="_blank">Boxerul: Atletul cu Suflet de Copil - Tot ce trebuie să știi despre una dintre cele mai iubite rase de câini din lume</a>
		</h4>

		<div class="-g-post-slide-content">
							Povestea unui campion: Istoria rasei Boxer   De la câine de vânătoare la companion loial și protector – află cum a evoluat Boxerul din Germania secolului XIX până astăzi.  Boxerii sunt o rasa de caini de talie medie-mare, cunoscuti pentru personalitatea lor jucausa, energie si loialitate. Istoria acestei rase este strans legata de Germania, unde a fost dezvoltata in secolul al XIX-lea. Iata cateva puncte...
				<a class="-g-post-readMore" href="https://www.petmax.ro/blog/boxer-rasa-de-caini-descopera-de-ce-este-iubita.html">Citeste mai mult <i class="" aria-hidden="true"></i></a>
					</div>
	</div>
</div></div></div></div>											
											
											
											
											
											
											
											
											
											
											
									<div class="owl-controls clickable"><div class="owl-pagination"><div class="owl-page active"><span class=""></span></div><div class="owl-page"><span class=""></span></div><div class="owl-page"><span class=""></span></div><div class="owl-page"><span class=""></span></div><div class="owl-page"><span class=""></span></div><div class="owl-page"><span class=""></span></div></div><div class="owl-buttons"><div class="owl-prev"><i class="fa fa-angle-left"></i></div><div class="owl-next"><i class="fa fa-angle-right"></i></div></div></div></div>
			</div>
		</div>
	</div>

	</div>



	<script>
		$(document).ready(function(){

			$.Gomag.bind('Gomag.ajaxContentLoadedComplete', function(event, data){
				$.Gomag.eqProductRow();
			});
			$(document).on('Gomag.ajaxContentLoaded', function(event, data){

				if(data.lastProducts != ''){
					if($('.slide-item-recent .owl-item').length)
					{
						$('.slide-item-recent').data('owlCarousel').destroy();
					}
					$('.slide-item-recent').html(data.lastProducts);

					$('.slide-item-recent').owlCarousel({
						items: 4,
						navigation:true,
						pagination:false,
						itemsCustom : [
							[0,2],
							[479,2],
							[768,3],
							[979,3],
							[1199, 4],
							[1299, 4]
						]
					});

					if(data.stockAlertProducts !== undefined) {
						$.each(data.stockAlertProducts, function(i, v){
							$('.btn-flstockAlertBTN-list'+v).each(function (){
								$(this).find('i').removeClass('fa-bell-o').addClass('fa-check');
								$(this).prop("onclick", null).off("click");
							});
						});
					}
					$('.__recentProducts').removeClass('hide');
					$.Gomag.trigger('Gomag.ajaxContentLoadedComplete');
				}
			});

		});
	</script>

	<div class="container-h container-bg clearfix hide __recentProducts">
		<div class="carousel-slide">
			<div class="holder">
				<div class="title-carousel">

					<p class="title">
						Ultimele produse vizualizate
					</p>

					<hr>
				</div>
				<div class="carousel slide-item-recent"></div>
			</div>
		</div>
	</div> <!-- end carousel-box -->



<script>
	$(document).ready(function(){
		$.Gomag.trigger('Category/Loaded');
	})
</script>

			<!-- BLOCK:26fa9d007d5a938518789a448032143e start -->
<div id="-g-footer-general-before"></div>

	<div class="bottom-section container-h full">
		<div class="holder">
			<div class="container-h flex-box clearfix">
									
<div class="col newsletter">
	<p class="title">Newsletter
		<span>Nu rata ofertele si promotiile noastre</span>
	</p>
	<form id="main-newsletter-form" class="newsletter-form " data-nzm-identify="1">
				<input id="_emailAddress" type="text" placeholder="Adresa de email" data-nzm="email" data-nzm-focusout="1">
		<input type="submit" id="_subscribe" value="Aboneaza-te">

		<div class="custom-chk"><label class="agreement-label -g-agreement-NewsletterInformation"><div class="new-checkbox fl"><input type="checkbox" name="agreeNewsletterInformation" value="25b7a9a88b28c331b429ec6b14529772" class="styleApplied"></div> <span class="agreement-text">Vreau sa primesc newsletter cu promotiile magazinului. Afla mai multe in <a href="https://www.petmax.ro/politica-de-confidentialitate" onclick="$.Gomag.openPopupWithData('#info-btn', {iframe : {css : {width : '600px'}}, src: 'https://www.petmax.ro/politica-de-confidentialitate?type=popup'});" class="-g-agreement-link -g-no-url">Politica de Confidentialitate</a></span></label></div>
	</form>
</div>

<script>
	$(document).ready(function(){
		$('#_subscribe').on('click', function(e){
			e.preventDefault();
			$('#_emailAddress').attr('name', 'email');
			

			$.post('https://www.petmax.ro/abonare-newsletter', $('#main-newsletter-form').serializeArray(), function(data){
				var result = data.result;

				var p = 'error';

				if(result == 1) {
					p = 'succes';
				} else if(result == 11) {
					p = 'succesOptIn';
				} else if(result == 2) {
					p = 'mail_exists';
				} else if(result == -1) {
					p = 'mail_exists';
				} else if(result == 'noUserAgreement') {
					p = 'noUserAgreement';
				}
				if(p == 'succes' || p == 'succesOptIn' || p == 'mail_exists')
				{
					var values ={email:$('#_emailAddress').val()};
					$.Gomag.trigger('INFO_USER',{data:values});

					$('#_emailAddress').val('');
										$('.-g-agreement-NewsletterInformation').find('input[name="agreeNewsletterInformation"]').attr('checked', false);
				}
				if((p == 'succes' || p == 'succesOptIn' || p == 'mail_exists') && $.Gomag.getWidgets('popup:newletterSubscriptionConfirm') !== false)
				{
					$.Gomag.triggerPopup('popup:newletterSubscriptionConfirm');
				}
				else
				{
					$.Gomag.openDefaultPopup(undefined, {
						src : 'https://www.petmax.ro/iframe-newsletter?p='+p,
						iframe : {css : {width : '400px'}}
					});
				}
			}, "json");
		});
	});
</script>

				
									
<div class="col social">
	<p class="title">Social
		<span>Urmareste-ne in social media</span>
	</p>
	<ul>
					<li>
				<a target="_blank" href="https://www.facebook.com/www.petmax.ro/?modal=admin_todo_tour" aria-label="Facebook" rel="noopener nofollow">
					<i class="fa fa-facebook"></i>
				</a>
			</li>
																			</ul>
</div>
				
									
<div class="col support">
	<p class="title">Suport clienti
		<span>Luni-Vineri 9-16:30</span>
	</p>
	
			<a href="tel:0215558662" class="support-contact">
			<i class="fa fa-phone" aria-hidden="true"></i> 0215558662
		</a>
		
			<a href="tel:0770746657" class="support-contact -g-contact-phone2">
			<i class="fa fa-phone" aria-hidden="true"></i> 0770746657
		</a>
		
			<a href="mailto:contact@petmax.ro" data-contact="bWFpbHRvOmNvbnRhY3RAcGV0bWF4LnJv" class="support-contact">
			<i class="fa fa-envelope-o" aria-hidden="true"></i>
			contact@petmax.ro
		</a>
	</div>							</div>
		</div>
	</div> <!-- end bottom-section -->

<footer class="container-h full" id="-g-footer-general">
	<div class="main-footer container-h container-bg clearfix">
		<div class="row">

									
						<div class="col-md-3 col-xs-4 col">

													<div class="-g-footer-group">
						<p class="title">
															<a href="#" rel="  " title="&quot;Informatii" generale&quot;="" class="  -g-no-url">
										Informatii Generale
								</a> <i class="fa fa-angle-down" aria-hidden="true"></i>
													</p>
													<ul class="footer-submenu" data-block="footerFirstColumnLinks">
																	<li>
									<a href="https://www.petmax.ro/despre-noi" rel="  " class=" ">
										Despre noi
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/cum-cumpar" rel="  " class=" ">
										Cum Cumpar
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/termeni-si-conditii" rel="  " class=" ">
										Termeni si Conditii
									</a></li>
																	<li>
									<a href="https://anpc.ro/" rel="  " class=" ">
										ANPC
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/politica-de-confidentialitate" rel="  " class=" ">
										Politica de Confidentialitate
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/politica-de-cookies" rel="  " class=" ">
										Politica Cookies
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/contact" rel="  " class=" ">
										Contact
									</a></li>
															</ul>
											</div>
							</div>
					<div class="col-md-3 col-xs-4 col">

													<div class="-g-footer-group">
						<p class="title">
															<a href="#" rel="  " title="&quot;Comenzi" si="" livrari&quot;="" class="  -g-no-url">
										Comenzi si Livrari
								</a> <i class="fa fa-angle-down" aria-hidden="true"></i>
													</p>
													<ul class="footer-submenu" data-block="footerFirstColumnLinks">
																	<li>
									<a href="https://www.petmax.ro/metode-de-plata" rel="  " class=" ">
										Metode de Plata
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/iframe-info" rel="  " class=" ">
										Cere Informatii
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/confidentialitate" rel="  " class=" ">
										Confidentialitate
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/despre-noi" rel="  " class=" ">
										Despre noi
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/politica-de-retur" rel="  " class=" ">
										Politica de Retur
									</a></li>
																	<li>
									<a href="https://www.petmax.ro/program-de-fidelitate-2" rel="  " class=" ">
										Program de fidelitate
									</a></li>
															</ul>
											</div>
							</div>
			
			<div class="col-md-2 col-xs-4 col -g-footer-company-data">
				
<p class="title">Date comerciale <i class="fa fa-angle-down" aria-hidden="true"></i></p>
<ul class="footer-submenu">
	<li class="-g-company-name"><strong>Zuzi Vet Farmaxia SRL 1</strong></li>
	<li>J40/329/2018</li>
	<li>RO 38680974</li>
	<li>Bulevardul Uverturii Nr. 83</li>
	<li>Bucuresti, Bucuresti</li>
	<li></li>
			<li class="-g-facebook-send-message">
			<script>
			(function(d, s, id) {
			  var js, fjs = d.getElementsByTagName(s)[0];
			  if (d.getElementById(id)) return;
			  js = d.createElement(s); js.id = id;
			  js.src = "https://connect.facebook.net/ro_RO/sdk/xfbml.customerchat.js";
			  fjs.parentNode.insertBefore(js, fjs);
			}(document, 'script', 'facebook-jssdk'));
			</script>
			<div class="fb-messengermessageus" messenger_app_id="492889641423322" page_id="111227197258509" color="blue" size="large">
			</div>
		</li>
	</ul>
			</div>

			<div class="col-md-4 col-xs-12 col col-right">
				
<div class="payment-accepted" id="-g-payment-accepted">
					<div style="display: inline-block;">
									<div style="width: 100%; height: 100%; max-width: 250px; max-height: 50px; background-color: transparent;"><img title="NETOPIA Payments" src="https://mny.ro/np-black-0.svg" style="width: 100%; height: 100%; cursor: pointer;"></div><script src="https://mny.ro/npId.js?p=125280" type="text/javascript" data-contrast-color="#FFFFFF"></script>
							</div>

											
										
			<a href="https://reclamatiisal.anpc.ro/" target="_blank" rel="nofollow noopener"><img src="data:image/svg+xml,%3Csvg%20viewBox='0%200%20250%2050'%20xmlns='http://www.w3.org/2000/svg'%3E%3Crect%20fill='%23ffffff'%20fill-opacity='0'%20width='100%25'%20height='100%25'%20/%3E%3C/svg%3E" data-src="https://gomagcdn.ro/themes/fashion/gfx/sal.png" alt="SAL" title="SAL" class="img-responsive lazyload" width="250" height="50"></a>
		<a href="https://europa.eu/youreurope/business/dealing-with-customers/solving-disputes/alternative-dispute-resolution/index_ro.htm" target="_blank" rel="nofollow noopener"><img src="data:image/svg+xml,%3Csvg%20viewBox='0%200%20250%2050'%20xmlns='http://www.w3.org/2000/svg'%3E%3Crect%20fill='%23ffffff'%20fill-opacity='0'%20width='100%25'%20height='100%25'%20/%3E%3C/svg%3E" data-src="https://gomagcdn.ro/themes/fashion/gfx/sol.png" alt="SOL" title="SOL" class="img-responsive lazyload" width="250" height="50"></a>
	<a href="http://www.ansvsa.ro/industrie-si-afaceri/comert-online-pmv/" target="_blank"><img class="img-responsive lazyload" src="https://gomagcdn.ro/domains/petmax.ro/files/files/logovet-5559.png" width="200" height="167" style="margin-top:10px;"></a></div>				
<p class="copyright">©Copyright Zuzi Vet Farmaxia SRL 1 2025
						<span>Platforma E-commerce by Gomag</span>
			</p>
<div class="-g-footer-copyright-block" data-block="FooterCopyrightBlock">
</div>
			</div>

			<div class="-g-footer-affiliate-block" data-block="FooterAffiliateBlock">
				
						<div class="gomag_footer_end">
				<script type="text/javascript" src="https://event.2performant.com/javascripts/postmessage.js"></script>
<script type="text/javascript">
window.dp_network_url = 'event.2performant.com';
window.dp_campaign_unique = '07e65acfe';
window.dp_cookie_result = function(data){
if(data && data.indexOf(":click:")) {
jQuery(".-g-company-name").hide();
} else {
jQuery(".-g-company-name").show();
}
}
xtd_receive_cookie();
</script>
			</div>
						</div>
		</div>
	</div>
</footer> <!-- end main-footer --><!-- BLOCK:26fa9d007d5a938518789a448032143e end -->			<div id="top"><a href="#top" aria-label="scroll top" style="opacity: 0; visibility: hidden; transform: translateX(50px);"><i class="fa fa-angle-up"></i></a></div>
		</div><div class="menu_slideout"><i class="fa fa-close menu-close"></i><i class="fa fa-close filter-close"></i></div><iframe id="_hjSafeContext_54656555" title="_hjSafeContext" tabindex="-1" aria-hidden="true" src="about:blank" style="display: none !important; width: 1px !important; height: 1px !important; opacity: 0 !important; pointer-events: none !important;"></iframe><iframe id="xtd_receiver_0.5996402232333127" height="1" width="1" scrolling="no" marginheight="0" marginwidth="0" frameborder="0" src="https://event.2performant.com/events/cookie_get?campaign_unique=07e65acfe#https%3A%2F%2Fwww.petmax.ro%2Fhrana-uscata-pisici"></iframe> <!-- end wrapper -->

		
		<script>

			if($.Gomag.isMobile()){
				$($GomagConfig.bannerDesktop).remove()
				$($GomagConfig.bannerMobile).removeClass('hideSlide');
			} else {
				$($GomagConfig.bannerMobile).remove()
				$($GomagConfig.bannerDesktop).removeClass('hideSlide');
			}

			$(document).ready(function(){
				$(document).on('click', '.setCompare', function(){
					if(!$(this).hasClass('ignoreChecked')){
						if($(this).children('.new-checkbox').hasClass('checked')){
							$(this).children('.new-checkbox').removeClass('checked');
							$(this).children('.compareCk').prop('checked', false);
						} else {
							$(this).children('.new-checkbox').addClass('checked');
							$(this).children('.compareCk').prop('checked', true);
						}
					}
					var remove = $(this).children('.new-checkbox').hasClass('checked') ? 0 : $(this).attr('data-product');
					$.get('https://www.petmax.ro/set-compare', {product: $(this).attr('data-product'), removeProduct: remove}, function(data){

						if(data.count > 1){
							$.Gomag.openDefaultPopup(undefined, {
								src : 'https://www.petmax.ro/get-compare',
								iframe : {css : {width : '1400px'}}
							});
						} else if(data.count == 1) {
							showInfoCompare();
						}
					}, 'json')
				});
			});

			//scroll to top
			$("a[href='#top']").click(function(){return $("html, body").animate({scrollTop:0},"fast"),!1})
			var lastScrollTop = 0;
			$(window).scroll(function(){
				if($(window).scrollTop()>100){
					var st = $(this).scrollTop();
					if (st < lastScrollTop){
						$("#top a").css({opacity:"1",visibility:"visible",transform:"translateX(0)"})
					} else {
						$("#top a").css({opacity:"0",visibility:"hidden",transform:"translateX(50px)"})
					}
					lastScrollTop = st;
				}else {
					$("#top a").css({opacity:"0",visibility:"hidden",transform:"translateX(50px)"})
				}
			});

			$(document).on('click', '.-g-no-url', function(e){ e.preventDefault(); })

		</script>

		<script src="https://gomagcdn.ro/themes/fashion/js/plugins.js?v=92751324-4.213"></script>
		<script async="" src="https://gomagcdn.ro/themes/fashion/js/plugins-async.js?v=92751324-4.213"></script>

		
					<script src="https://www.petmax.ro/theme/default.js?v=31665000518"></script>
				<script src="https://gomagcdn.ro/themes/fashion/js/menu-mobile.js?v=92751324-4.213"></script>

		<script id="gjs-dev" src="https://gomagcdn.ro/themes/fashion/js/dev.js?v=92751324-4.213" data-values="{&quot;seeMore&quot;: &quot;Vezi mai multe&quot;,&quot;seeLess&quot;: &quot;Vezi mai putine&quot;}"></script>

									<script>

	var gaProducts = [];
	var gaCurrency = {};
	var gaListIds = [];
	var gaListNames = [];
					var product = {};
		product.item_id = "1787";
		product.item_name = "VET-92";
		product.index = "0";
		product.item_brand = "VET EXPERT";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "80 Bucati";
		product.price = 18.38;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "21",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("VET-92");
		gaListIds.push("1787");
		
					var product = {};
		product.item_id = "252";
		product.item_name = "ROY-213";
		product.index = "1";
		product.item_brand = "Royal Canin";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "2 kg";
		product.price = 84.6;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "11",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("ROY-213");
		gaListIds.push("252");
		
					var product = {};
		product.item_id = "243";
		product.item_name = "ROY-223";
		product.index = "2";
		product.item_brand = "Royal Canin";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "400 g";
		product.price = 28.32;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "11",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("ROY-223");
		gaListIds.push("243");
		
					var product = {};
		product.item_id = "57";
		product.item_name = "PUR-14";
		product.index = "3";
		product.item_brand = "PURINA";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "15 kg";
		product.price = 202.65;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "11",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("PUR-14");
		gaListIds.push("57");
		
					var product = {};
		product.item_id = "1202";
		product.item_name = "VET-47";
		product.index = "4";
		product.item_brand = "VET EXPERT";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "2 kg";
		product.price = 77.64;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "11",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("VET-47");
		gaListIds.push("1202");
		
					var product = {};
		product.item_id = "3234";
		product.item_name = "BRI-77";
		product.index = "5";
		product.item_brand = "Brit";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "85 g";
		product.price = 5.36;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "11",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("BRI-77");
		gaListIds.push("3234");
		
					var product = {};
		product.item_id = "251";
		product.item_name = "ROY-212";
		product.index = "6";
		product.item_brand = "Royal Canin";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "400 g";
		product.price = 24.61;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "11",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("ROY-212");
		gaListIds.push("251");
		
					var product = {};
		product.item_id = "2998";
		product.item_name = "ROY-375";
		product.index = "7";
		product.item_brand = "Royal Canin";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "1 x 85 g";
		product.price = 7.15;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "11",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("ROY-375");
		gaListIds.push("2998");
		
					var product = {};
		product.item_id = "55";
		product.item_name = "PUR-13";
		product.index = "8";
		product.item_brand = "PURINA";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "15 kg";
		product.price = 203.65;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "11",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("PUR-13");
		gaListIds.push("55");
		
					var product = {};
		product.item_id = "250";
		product.item_name = "ROY-194";
		product.index = "9";
		product.item_brand = "Royal Canin";
		product.item_category = "Hrana Uscata Pisici";
		product.item_variant = "10 kg";
		product.price = 376.44;
		product.quantity = "1";
		product.currency = "RON";
		product.item_vat= "11",
		product.category = "Hrana Uscata Pisici";
		gaProducts.push(product);
		gaListNames.push("ROY-194");
		gaListIds.push("250");
		
			gtag("event", "view_item_list", {
  item_list_id: gaListIds,
  item_list_name: gaListNames,
  items: gaProducts
});

	
	
	
	$.Gomag.bind('Product/Box/Click', function enhancedAnalyticsV4(queue){
		$.Gomag.asyncClickBlock(queue);
		if(
			typeof(gaProducts) != 'undefined'
			&& 
			gaProducts[queue.data.product] != undefined
		)
		{
			var clickProduct = gaProducts[queue.data.product];
		}
		else
		{
			var clickProduct = {};
			var productId = queue.data.product;
			
			var envData = $.Gomag.getEnvData();
			var products = envData.products;
	
			if(products[productId] !== undefined){

				var dataProduct = products[productId];
				
				clickProduct.item_id = dataProduct.id ;
				clickProduct.item_name =  dataProduct.sku ;
				clickProduct.item_brand = dataProduct.brand;
				clickProduct.item_category = dataProduct.category;
				clickProduct.item_vat = dataProduct.vat;
				clickProduct.price = parseFloat(dataProduct.price).toFixed(2);
				clickProduct.quantity = 1;
				
			}
		}
		
		gtag("event", "select_item", {
		  items: [clickProduct]
		});
		setTimeout(function(){ $.Gomag.asyncClickComplete(queue);}, 200);
	});
</script><!-- Google Code for Remarketing Tag -->
<!--------------------------------------------------
Remarketing tags may not be associated with personally identifiable information or placed on pages related to sensitive categories. See more information and instructions on how to setup the tag on: http://google.com/ads/remarketingsetup
--------------------------------------------------->
<script type="text/javascript">
var google_tag_params = {
ecomm_prodid: ['VET-92','ROY-213','ROY-223','PUR-14','VET-47','BRI-77','ROY-212','ROY-375','PUR-13','ROY-194','ROY-245','BRI-79','ROM-21','EQU-4','ROY-369','ROY-229','ROY-200','CHERI-6','ZAZA-3','ROY-2','ROY-4','ROY-355','ROY-366','ROY-379'],
dynx_itemid: ['VET-92','ROY-213','ROY-223','PUR-14','VET-47','BRI-77','ROY-212','ROY-375','PUR-13','ROY-194','ROY-245','BRI-79','ROM-21','EQU-4','ROY-369','ROY-229','ROY-200','CHERI-6','ZAZA-3','ROY-2','ROY-4','ROY-355','ROY-366','ROY-379'],
ecomm_pagetype: 'category',
ecomm_totalvalue: [18.3755,84.5997,28.3185,202.6500,77.6425,5.3600,24.6078,7.1517,203.6500,376.4436,132.6831,5.3600,60.0800,191.9000,5.5068,376.4436,110.0469,8.0400,7.3470,107.8707,364.9041,30.2808,88.9359,7.1517]};
</script>
<script type="text/javascript">
/* <![CDATA[ */
var google_conversion_id = '25987833-3';
var google_custom_params = window.google_tag_params;
var google_remarketing_only = true;
/* ]]> */
</script>
<script type="text/javascript" src="//www.googleadservices.com/pagead/conversion.js">
</script>
<noscript>
<div style="display:inline;">
<img height="1" width="1" style="border-style:none;" alt="" src="//googleads.g.doubleclick.net/pagead/viewthroughconversion/25987833-3/?value=0&amp;guid=ON&amp;script=0"/>
</div>
</noscript><script>
	fbq('trackCustom', 'ViewCategory', {
		content_name: 'Hrana Uscata Pisici',
		content_category: 'Hrana Uscata Pisici',
		content_ids: ['VET-92','ROY-213','ROY-223','PUR-14','VET-47','BRI-77','ROY-212','ROY-375','PUR-13','ROY-194'],
		content_type: 'product'
	});
</script>
<script>
	$.Gomag.bind('Product/Add/To/Cart/After', function(eventResponse, properties)
	{
		if(properties.product == undefined)
		{
			return false;
		}
		var product = properties.product;

		fbq('track', 'AddToCart', {
			content_name: product.name,
    		content_category: product.category,
    		content_ids: [product.sku],
    		content_type: 'product',
    		value: parseFloat(product.price).toFixed(2),
    		currency: String(product.currency).toLowerCase() == 'lei' ? 'RON' : product.currency
		});
	});
</script>
<script>
	$.Gomag.bind('Product/Add/To/Wishlist/After', function(eventResponse, properties)
	{

		if(properties.product == undefined)
		{
			return false;
		}
		var product = properties.product;
		fbq('track', 'AddToWishlist', {
			content_name: product.name,
    		content_category: product.category,
    		content_ids: [product.sku],
    		content_type: 'product',
    		value: parseFloat(product.price).toFixed(2),
    		currency: String(product.currency).toLowerCase() == 'lei' ? 'RON' : product.currency
		});
	});
</script>
<script type="application/ld+json">
[
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Servetele umede Antibacterial Pet WET Wipes, BABY POWDER- pachet 80 buc",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/servetele-umede-absorbant-plus-antibacterian-pet-wipes-aloe-vera-80-bucati-copie-1787-8871.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/servetele-umede-antibacterial-pet-wet-wipes-baby-powder-pachet-80-buc.html",
	  "description": "Servetele umede Antibacterial Pet WET Wipes, BABY POWDER- pachet 80 buc   Servetele umede pentru igiena zilnica a animalelor de companie.   Produse testate dermatologic.  Fara Alcool si Parabeni  Delicate si catifelate, nu afecteaza pielea.  PH specific animalelor de companie!  Capac de sigilare pentru a pastra umiditatea!  Indicate chiar si pentru animalele cu piele sensibila!  ATENTIE: A nu se lasa la indemana copiilor! Aruncati deseurile in mod responsabil  Culoare servetel: alb",
	  "sku": "VET-92",
	  "mpn": "VET-92",
	  "brand": {
		"@type": "Brand",
		"name": "VET EXPERT",
		"url": "https://www.petmax.ro/produse/vet-expert"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "18.38",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/servetele-umede-antibacterial-pet-wet-wipes-baby-powder-pachet-80-buc.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Feline Sterilised 37, 2 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canine-Feline-Sterilised-37,-2-kg.jpg-252-2856.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-2-kg.html",
	  "description": "Royal Canin Feline Sterilised 37    &amp;#183; Hran&amp;#259; echilibrat&amp;#259; &amp;#537;i complet&amp;#259; special adaptat&amp;#259; nevoilor nutri&amp;#539;ionale ale pisicilor adulte sterlizate, cu v&amp;#226;rsta cuprins&amp;#259; &amp;#238;ntre 1 &amp;#537;i 7 ani  &amp;#183;   Controlul greut&amp;#259;&amp;#539;ii    &amp;#183; Dup&amp;#259; sterilizare, necesarul energetic al pisicii scade. Sterilised 37 ajut&amp;#259; la limitarea riscului de cre&amp;#537;tere &amp;#238;n greutate datorit&amp;#259; con&amp;#539;inutului moderat de gr&amp;#259;simi &amp;#537;i a por&amp;#539;iilor zilnice de hran&amp;#259; atent dozate.  Aparat urinar s&amp;#259;n&amp;#259;tos    &amp;#183; Pisicile sterilizate au o predispozi&amp;#539;ie mai mare c&amp;#259;tre afec&amp;#539;iunile urinare. Sterilised 37 sus&amp;#539;ine s&amp;#259;n&amp;#259;tatea aparatului urinar prin con&amp;#539;inutul echilibrat de minerale.  Con&amp;#539;inut proteic ridicat    &amp;#183; Ajut&amp;#259; la men&amp;#355;inerea masei musculare prin aportul ridicat de proteine.  Un plus de l-carnitin&amp;#259;    &amp;#183; Re&amp;#539;et&amp;#259; &amp;#238;mbog&amp;#259;&amp;#539;it&amp;#259; cu L-Carnitin&amp;#259;, ce ajut&amp;#259; la metabolizarea gr&amp;#259;similor &amp;#537;i men&amp;#539;inerea greuta&amp;#539;ii ideale.  COMPOZI&amp;#354;IE    protein&amp;#259; deshidratat&amp;#259; de pas&amp;#259;re, porumb, izolat proteic vegetal*, fibre vegetale, gr&amp;#259;simi animale, proteine animale hidrolizate, orez, gr&amp;#226;u, pulp&amp;#259; de sfecl&amp;#259;, gluten de porumb, drojdii, minerale, ulei de pe&amp;#351;te, Fructo-Oligo-Zaharide (FOS), ulei de soia.  ADITIVI (per kg):  Aditivi nutri&amp;#355;ionali: Vitamina A: 19000UI, Vitamina D3: 1000UI, E1 (Fier): 31mg, E2 (Iod): 3,1mg, E4 (Cupru): 10mg, E5 (Mangan): 41mg, E6 (Zinc): 122mg, E8 (Seleniu): 0,05mg, L-carnitin&amp;#259;: 100mg- Aditivi tehnologici: Clinoptilolit de origine sedimentar&amp;#259;: 10g- Aditivi zootehnici: Clorur&amp;#259; de amoniu: 5g- Conservan&amp;#355;i- Antioxidan&amp;#355;i.  CONSTITUEN&amp;#354;I ANALITICI:  Proteine: 37%- Gr&amp;#259;simi: 12%- Cenu&amp;#351;&amp;#259;: 8,2%- Celuloz&amp;#259; brut&amp;#259;: 6,2%.  *L.I.P.: protein&amp;#259; selec&amp;#355;ionat&amp;#259; datorit&amp;#259; gradului s&amp;#259;u ridicat de asimilare.  Ghid de hranire:      GREUTATEA PISICII   3 kg   4 kg   5 kg   6 kg   NORMOPONDERAL&amp;#258;               HR&amp;#258;NIRE EXCLUSIV CU CROCHETE   47 g   57 g   67 g   76 g   HR&amp;#258;NIRE MIXT&amp;#258; (HRAN&amp;#258; UMED&amp;#258; + CROCHETE)   1 plic Sterilised + 30 g crochete   1 plic Sterilised + 41 g crochete   1 plic Sterilised + 51 g crochete   1 plic Sterilised + 60 g crochete                  SUPRAPONDERAL&amp;#258;               HR&amp;#258;NIRE EXCLUSIV CU CROCHETE   37 g   46 g   54 g   61 g   HR&amp;#258;NIRE MIXT&amp;#258; (HRAN&amp;#258; UMED&amp;#258; + CROCHETE)   1 plic Sterilised + 21 g crochete   1 plic Sterilised + 29 g crochete   1 plic Sterilised + 37 g crochete   1 plic Sterilised + 44 g crochete",
	  "sku": "ROY-213",
	  "mpn": "ROY-213",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  		"aggregateRating": {
			"@type": "AggregateRating",
			"ratingValue": "5",
			"reviewCount": "2",
			"bestRating": "5",
			"worstRating": "1"
		},
	   			  "review": [
	  	  	  
	  	  
	  	   {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Lucia Ispas"
			},
		  "datePublished": "2025-04-30 12:39:26",
		  "description": "Un produs foarte bun, la un preț competitiv.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Emanuela Alexandru"
			},
		  "datePublished": "2024-06-25 21:58:18",
		  "description": "Foarte mulțumită de acest site, sunt corecți și comanda vine imediat,voi continua sa comand de aici",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}	  ],
	  	  "offers": {
		"@type": "Offer",
		"price": "84.60",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-2-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Kitten, 400 g",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-kitten-400-g-198613.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-kitten-400-g.html",
	  "description": "Royal Canin Kitten   Caracteristici/beneficii principale      Sistem imunitar puternic    Dezvoltare armonioas&amp;#259;    Digestie s&amp;#259;n&amp;#259;toas&amp;#259;   Cre&amp;#537;terea este o etap&amp;#259; esen&amp;#539;ial&amp;#259; &amp;#238;n via&amp;#539;a pisoiului dumneavoastr&amp;#259;, deoarece este o perioad&amp;#259; de mari schimb&amp;#259;ri, descoperiri semnificative &amp;#537;i noi experien&amp;#539;e. &amp;#206;n aceast&amp;#259; perioad&amp;#259;, este important s&amp;#259; v&amp;#259; asigura&amp;#539;i c&amp;#259; pisoiul prime&amp;#537;te  aportul optim de nutrien&amp;#539;i pentru a-i sus&amp;#539;ine cre&amp;#537;terea &amp;#537;i dezvoltarea s&amp;#259;n&amp;#259;toas&amp;#259;.   Recomandat&amp;#259; pisoilor cu v&amp;#226;rsta de p&amp;#226;n&amp;#259; la 12 luni, solu&amp;#539;ia nutri&amp;#539;ional&amp;#259; ROYAL CANIN&amp;#174; Kitten ofer&amp;#259; o formul&amp;#259; special conceput&amp;#259; pentru a r&amp;#259;spunde  cerin&amp;#539;elor nutri&amp;#539;ionale ale pisoiului aflat &amp;#238;n a doua etap&amp;#259; de cre&amp;#537;tere.   A doua etap&amp;#259; a cre&amp;#537;terii este o perioad&amp;#259; cheie pentru pisoiul dumneavoastr&amp;#259;, deoarece sistemul imunitar al acestuia &amp;#238;nc&amp;#259; se dezvolt&amp;#259; treptat. Formula nutri&amp;#539;ional&amp;#259; ROYAL CANIN&amp;#174; Kitten sus&amp;#539;ine mecanismele naturale de ap&amp;#259;rare ale pisoiului dumneavoastr&amp;#259; &amp;#238;n aceast&amp;#259; perioad&amp;#259;, mai ales datorit&amp;#259; complexului brevetat de antioxidan&amp;#539;i, incluz&amp;#226;nd vitamina E,  foarte benefic&amp;#259;.   Deoarece sistemul digestiv al pisoiului dumneavoastr&amp;#259; este &amp;#238;ntr-o etap&amp;#259; delicat&amp;#259; de dezvoltare, formula nutri&amp;#539;ional&amp;#259;  ROYAL CANIN&amp;#174; Kitten  are o tolerabilitate digestiv&amp;#259; sporit&amp;#259;, gra&amp;#539;ie con&amp;#539;inutului de L.I.P, o protein&amp;#259; selectat&amp;#259;  datorit&amp;#259; nivelului s&amp;#259;u de digestibilitate de 90%, precum &amp;#537;i prebioticelor, de pild&amp;#259; FOS.   Etapa de cre&amp;#537;tere &amp;#238;n care se afl&amp;#259; acum pisoiul poate fi destul de intens&amp;#259; ca urmare a numeroaselor schimb&amp;#259;ri fizice; din acest motiv,  solu&amp;#539;ia nutri&amp;#539;ional&amp;#259; ROYAL CANIN&amp;#174; Kitten asigur&amp;#259;  un aport optim de proteine, precum &amp;#537;i  un mix perfect echilibrat de vitamine &amp;#537;i minerale, de exemplu vitamina D &amp;#537;i calciu. Mai mult, con&amp;#539;inutul energetic ridicat al acestei formule este conceput special pentru a corespunde nivelului de activitate ale pisoiului.    Pentru a r&amp;#259;spunde preferin&amp;#539;elor individuale ale fiec&amp;#259;rei pisici, formula nutri&amp;#539;ional&amp;#259; ROYAL CANIN&amp;#174; Kitten este disponibil&amp;#259; &amp;#537;i  &amp;#238;n variant&amp;#259; umed&amp;#259; &amp;#238;n sos delicios sau  sub form&amp;#259; de pateu. Dac&amp;#259; ave&amp;#539;i &amp;#238;n vedere  hr&amp;#259;nirea mixt&amp;#259;, nu trebuie dec&amp;#226;t s&amp;#259; urma&amp;#539;i recomand&amp;#259;rile noastre pentru a v&amp;#259; asigura c&amp;#259; pisica dumneavoastr&amp;#259; prime&amp;#537;te  mixul precis de hran&amp;#259; umed&amp;#259; &amp;#537;i uscat&amp;#259; pentru beneficii optime.    La  ROYAL CANIN&amp;#174;   ne-am angajat s&amp;#259; oferim cele mai precise solu&amp;#539;ii nutri&amp;#539;ionale adaptate cerin&amp;#539;elor animalului dumneavoastr&amp;#259; de companie. Toate produsele noastre sunt supuse unui proces amplu de control al calit&amp;#259;&amp;#539;ii pentru a garanta calitatea optim&amp;#259; a hranei, precum &amp;#537;i pentru a r&amp;#259;spunde  cerin&amp;#539;elor nutri&amp;#539;ionale specifice &amp;#537;i stilului de via&amp;#539;&amp;#259; al pisoiului dumneavoastr&amp;#259;. Aceasta &amp;#238;nseamn&amp;#259; c&amp;#259;, atunci c&amp;#226;nd pisoiul dumneavoastr&amp;#259; este hr&amp;#259;nit cu ROYAL CANIN&amp;#174; Kitten, beneficiaz&amp;#259; de o formul&amp;#259; nutri&amp;#539;ional&amp;#259; complet&amp;#259; &amp;#537;i echilibrat&amp;#259;.        COMPOZI&amp;#538;IE:  protein&amp;#259; deshidratat&amp;#259; de pas&amp;#259;re, orez, gr&amp;#259;simi animale, porumb, izolat proteic vegetal*, proteine animale hidrolizate, fibre vegetale, pulp&amp;#259; de sfecl&amp;#259;, drojdii &amp;#537;i p&amp;#259;r&amp;#539;i componente de drojdii, ulei de pe&amp;#537;te, ulei de soia, minerale, tegumente &amp;#537;i semin&amp;#539;e de Psyllium (0.5%), Fructo-Oligo-Zaharide (FOS), drojdie hidrolizat&amp;#259; (surs&amp;#259; de manan-oligo-zaharide), extract de drojdie (surs&amp;#259; de betaglucani), ulei de Borago Officinalis, extract de g&amp;#259;lbenele (surs&amp;#259; de lutein&amp;#259;).      ADITIVI (per Kg):  Aditivi nutri&amp;#539;ionali: Vitamina A: 32000 IU, Vitamina D3: 900 IU, Vitamina E: 650 mg: E1 (Fier): 33 mg, E2 (Iod): 3.4 mg, E4 (Cupru): 10 mg, E5 (Mangan): 44 mg, E6 (zinc): 128 mg, E8 (Seleniu): 0.07 mg - Aditivi tehnologici: Clinoptilolit&amp;#259; de origine sedimentar&amp;#259;: 10 g &amp;#8211; Conservan&amp;#539;i &amp;#8211; Antioxidan&amp;#539;i.      CONSTITUEN&amp;#538;I ANALITICI:  Proteine: 32% - Gr&amp;#259;simi: 22% - Celuloz&amp;#259; brut&amp;#259;: 2,8% - Cenu&amp;#537;&amp;#259;: 7,9%   Ghid de hranire:        VaRSTA PISOIULUI   1-&gt;2 luni   3-&gt;4 luni   5-&gt;6 luni   7-&gt;12 luni                  GREUTATEA PISOIULUI   0.4-1 kg   1.3-2 kg   2.3-2.9 kg   3.1-4 kg   HRaNIRE EXCLUSIV CU CROCHETE   29-48 g   61-66 g   69-67 g   64-51 g   HRaNIRE MIXTa (HRANa UMEDa + CROCHETE)   1/2 conserva Mother&amp;Babycat + 4-23 g crochete   1/2 conserva Mother&amp;Babycat + 11-16 g crochete   1 plic Kitten + 48-46 g crochete   1 plic Kitten + 43-29 g crochete",
	  "sku": "ROY-223",
	  "mpn": "ROY-223",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "28.32",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-kitten-400-g.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Cat Chow Adult Ton si Somon 15 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/cat-chow-adult-ton-si-somon-15-kg-57-4124.png",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/cat-chow-adult-ton-si-somon-15-kg.html",
	  "description": "De ce CAT CHOW?    Din 1926, pisicile au inspirat PURINA&amp;#174;  cu comportamentul lor natural incredibil.   Pentru a le ajuta s&amp;#259; r&amp;#259;m&amp;#226;n&amp;#259; extraordinare &amp;#238;n mod natural, am creat CAT CHOW: o re&amp;#539;et&amp;#259; care con&amp;#539;ine proteine de calitate &amp;#537;i ingrediente naturale.   CAT CHOW con&amp;#539;ine &amp;#537;i Naturium&amp;#8482;  - o combina&amp;#539;ie specific&amp;#259; de fibre din surse naturale, precum &amp;#537;i o surs&amp;#259; natural&amp;#259; de prebiotic care &amp;#238;mbun&amp;#259;t&amp;#259;&amp;#539;e&amp;#537;te echilibrul microflorei intestinale &amp;#537;i sus&amp;#539;ine s&amp;#259;n&amp;#259;tatea digestiv&amp;#259; a pisicii. CAT CHOW ofer&amp;#259; o nutri&amp;#539;ie complet&amp;#259; &amp;#537;i echilibrat&amp;#259;, pentru ca pisica ta s&amp;#259; aib&amp;#259; parte de o via&amp;#539;&amp;#259; s&amp;#259;n&amp;#259;toas&amp;#259; &amp;#238;n mod natural.   F&amp;#259;r&amp;#259; arome, coloran&amp;#539;i &amp;#537;i conservan&amp;#539;i artificiali ad&amp;#259;uga&amp;#539;i.      Cat Chow Adult Ton si Somon  este o hrana completa si echilibrata pentru pisici adulte cu activitate normala. Cat Chow contine 3 surse naturale de proteina de inalta calitate precum carnea de vita pestele si carnea de pasare. Acestea ofera amino-acizi esentiali care alaturi de taurina sunt de o importanta vitala in functionarea normala a inimii ochilor si sistemului reproducator. Pe langa delicioasa combinatie de carne de vita peste si carne de pasare Cat Chow contine cele mai importante ingrediente oferite de natura: - morcovi: reprezinta o sursa excelenta de betacaroten care ajuta la pastrarea unui sistem imunitar puternic. -spanac: este bogat in fier si vitamine pentru mentinerea unui sistem circulator sanatos. - patrunjel: este bogat in vitamine esentiale si are proprietatea de a improspata respiratia. - cicoare: este o sursa naturala de substante prebiotice care ajuta la mentinerea unei digestii sanatoase si reduce mirosul neplacut al fecalelor. -rozmarin: este un antioxidant natural care ajuta in lupta impotriva radicalilor liberi. -seminte de rapita: reprezinta o sursa importanta de acizi grasi ( omega3 si omega6 ) care ajuta la mentinerea sanatoasa a pielii si blanii.     Marime   Greutate   Grame/zi   Mic   2-3 kg   35-50 g   Mediu   3-4.5 kg   50-80 g   Mare   4.5-6 kg   80-105 g",
	  "sku": "PUR-14",
	  "mpn": "PUR-14",
	  "brand": {
		"@type": "Brand",
		"name": "PURINA",
		"url": "https://www.petmax.ro/produse/purina"
	  },

	  		"aggregateRating": {
			"@type": "AggregateRating",
			"ratingValue": "5",
			"reviewCount": "13",
			"bestRating": "5",
			"worstRating": "1"
		},
	   			  "review": [
	  	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	   {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Iuliana Pap"
			},
		  "datePublished": "2025-09-08 01:15:19",
		  "description": "Foarte multumita ! Nimic de reprosat.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Cristian Mirzea"
			},
		  "datePublished": "2024-10-21 16:10:54",
		  "description": "Sunt foarte mulțumit de preț și de timpul de livrare. Știu că este o mâncare foarte bună și este prima data când comand Cat Chow Adult Ton și Somon.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Monica"
			},
		  "datePublished": "2024-09-01 15:57:24",
		  "description": "Comanda livrata a 2 zi .E foarte apreciata de pisicuțele mele cară manca cu plăcere, mulțumesc PetMax!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Luiza"
			},
		  "datePublished": "2024-08-17 19:51:03",
		  "description": "Hrană uscată de calitate superioara, pe care am luat-o la o reducere semnificativă. Motanii mei au apreciat-o în mod deosebit, o consuma cu mare placere.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Lacri"
			},
		  "datePublished": "2024-01-22 07:55:53",
		  "description": "Foarte bun, pisicile adora aceasta hrana. Cei de la PetMax au fost foarte prompti cu comanda, a venit f repede si in conditii bune.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Vlaicu Eduard"
			},
		  "datePublished": "2023-12-17 08:47:18",
		  "description": "Pisicuțele suntmulțumite!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Lacri"
			},
		  "datePublished": "2023-04-23 09:16:55",
		  "description": "Foarte bun! Pisicile mele adora acest produs. Am observat ca blanita lor este mai lucioasa, ele sunt mai energice si se simt f bine. Recomand!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Sararu Ana Maria"
			},
		  "datePublished": "2023-03-16 17:22:34",
		  "description": "Un sortiment preferat de pisicutele noastre,le mananca cu multa placere.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Monica Sferle"
			},
		  "datePublished": "2023-02-27 20:51:07",
		  "description": "Recomand cu încredere.  Pisica mea este foarte mulțumită!!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Ioana Pop"
			},
		  "datePublished": "2023-02-25 12:07:16",
		  "description": "Foarte bun produsul. A fost foarte bine ambalat conform cerintelor mele. Livrat la timp. Va multumesc!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Marcel Dorel"
			},
		  "datePublished": "2022-11-22 18:34:50",
		  "description": "Produs bun ,ambalare buna , transport rapid. Multumesc!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Cosmin Enache"
			},
		  "datePublished": "2022-06-14 16:54:09",
		  "description": "Foarte iubite de pisici",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Cosmin"
			},
		  "datePublished": "2022-06-03 22:32:43",
		  "description": "Foarte gustoase din moment ce pisicile le papă pe nerăsuflate de 5 stele",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}	  ],
	  	  "offers": {
		"@type": "Offer",
		"price": "202.65",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/cat-chow-adult-ton-si-somon-15-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "4T Veterinary Diet Intestinal Cat VetExpert, 2 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-gastro-intestinal-cat-400-g-copie-1202-8069.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/4t-veterinary-diet-intestinal-cat-vetexpert-2-kg.html",
	  "description": "4T Veterinary Diet Intestinal cat, 2 kg  este o hrana completa si echilibrata pentru pisici, recomandata in cazuri de dreglari ale absorbtiei intestinale si ale sistemului digestiv. Echilibreaza insuficientele datorate digestiei defectuoase si malabsorbtiei.   Specii tinta:  pisici  Instructiuni de hranire: Produsul indeplineste toate nevoile nutritionale zilnice ale pisicilor. Portiile initiale apar descrise in tabelul de pe ambalaj. Acestea pot fi impartite in doua sau trei ratii, dupa nevoi. Se recomanda consultarea unui medic veterinar inainte de inceperea/ prelungirea perioadei de administrare. Perioada recomandata pentru echilibrarea malabsorbtiilor din organism este de 3-12 saptamani, in timpul diareelor acute sau perioadelor de convalescenta 1-2 saptamani, iar in cazurile de insuficienta pancreatica cronica, pe tot parcursul vietii animalului. Animalul trebuie sa aiba in permanenta apa proaspata pentru baut.   Descriere:    Continutul scazut de Uleiuri si Grasimi recomanda 4T VETERINARY DIET INTESTINAL CAT in tratamentul tuturor afectiunilor digestive (Afectiuni Pancreatice).  Hrana contine electroliti si ingrediente cu grad de digestibilitate ridicat, alaturi de o cantitate redusa de grasimi.   Ingrediente:  Carne de pasare, porumb, uleiuri vegetale, gluten din faina de porumb, orez, amidon din porumb, fermenti din drojdie, ulei de peste, ovaz hidrolizat, proteine din cartofi, oua dezhidratate, pulpa de sfecla de zahar, ficat de pui hidrolizat, celuloza, minerale, clorura de sodiu, extract natural din calendula officinalis,seminte de Psyllium, inulina (FOS), MOS.   Ambalaj:  2 kg   Conditii de depozitare: A se depozita in loc ferit de umezeala si expunere directa la soare, la temperaturi de pana la 25&amp;#176;C.   Compusi analitici:    Proteine 38,00%   Grasimi si uleiuri 20,00%   Fibre 3,00%   Cenusa 8,50%   Calciu 1,10%   Fosfor 0,80%   Informatii suplimentare:   ATENTIE!  Doar pentru uz veterinar! A nu se lasa la indemana copiilor! Respectati instructiunile de administrare.  Contactati medicul veterinar inainte de folosirea sau prelungirea utilizarii acestui produs, deoarece pot aparea schimbari de dozaj sau mod de folosire in functie de simptomele individuale ale animalului.",
	  "sku": "VET-47",
	  "mpn": "VET-47",
	  "brand": {
		"@type": "Brand",
		"name": "VET EXPERT",
		"url": "https://www.petmax.ro/produse/vet-expert"
	  },

	  		"aggregateRating": {
			"@type": "AggregateRating",
			"ratingValue": "5",
			"reviewCount": "3",
			"bestRating": "5",
			"worstRating": "1"
		},
	   			  "review": [
	  	  	  
	  	  
	  	  
	  	   {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Raluca"
			},
		  "datePublished": "2024-11-09 20:53:47",
		  "description": "Foarte buna pentru pisici cu probleme gastrice.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Antonia Hentes"
			},
		  "datePublished": "2024-02-03 07:35:39",
		  "description": "Mancare de calitate pt pisicuta mea cu insuficienta pancreatica exocrina.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Lucian Buzea"
			},
		  "datePublished": "2023-04-24 08:53:57",
		  "description": "Produs bun, acceptat de toate pisicile  cu probleme medicale. Este o mâncare agreată fără probleme de pisici cu obiceiuri alimentare diferite.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}	  ],
	  	  "offers": {
		"@type": "Offer",
		"price": "77.64",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/4t-veterinary-diet-intestinal-cat-vetexpert-2-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Brit Care Cat Fillets in Gravy Choise Chicken 85 g",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/brit-care-cat-fillets-in-gravy-with-hearty-duck-85-g-copie-989460.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-choise-chicken-85-g.html",
	  "description": "Brit Care Cat Fillets in Gravy cu Pui, 85 g  este o hrana umeda super premium pentru pisici adulte cu carne delicioasa de pui, imbogatita cu catina.  Dieta felinei trebuie să fie diversă, gustoasă și, mai ales, sănătoasă. Pliculetele delicioase Brit Care servesc at&amp;acirc;t ca aliment complet, c&amp;acirc;t și ca un plus de varietate și aromă pe langa hrana uscata. Sunt potrivite &amp;icirc;n special pentru pisici foarte mofturoase sau pisici o dieta alimentara problematic. Aportul de cătină și nazturtiu ajută la prevenirea bolilor tractului urinar.  Caracteristici:   - Hrana umeda fara cereale  - 85% carne &amp;icirc;n fileuri  - Arome deosebite  - Antioxidanți naturali: extract de rozmarin  Compoziție:  file cu 85% carne (70% pui, 15% ficat), bulion, 1% cătină, 0,5% nazturtiu, minerale, amidon de mazăre.  Ingrediente analitice:  proteine brute 8,5%, grăsimi brute 4,0%, fibre brute 0,5%, cenușă brută 2,0%, umiditate 82,0%, calciu 0,25%, fosfor 0,2%, sodiu 0,3%.  Compoziție nutritivă:  vitamina D3 (E671) 250 UI, vitamina E (3a700) 150 mg, biotină (3a880) 0,5 mg, zinc (3b606) 12 mg, mangan (3b502) 3 mg, fier (3b103) 10 mg, cupru (3b405) ) 0,4 mg, iod (3b201) 0,7 mg, taurină (3a370) 500 mg, L-metionină (3c305) 2 000 mg.",
	  "sku": "BRI-77",
	  "mpn": "BRI-77",
	  "brand": {
		"@type": "Brand",
		"name": "Brit",
		"url": "https://www.petmax.ro/produse/brit"
	  },

	  		"aggregateRating": {
			"@type": "AggregateRating",
			"ratingValue": "5",
			"reviewCount": "1",
			"bestRating": "5",
			"worstRating": "1"
		},
	   			  "review": [
	  	  	  
	  	   {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Daniela Stoian"
			},
		  "datePublished": "2023-11-29 08:02:27",
		  "description": "Pisicuta mea le mănâncă cu mare placere",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}	  ],
	  	  "offers": {
		"@type": "Offer",
		"price": "5.36",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-choise-chicken-85-g.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Feline Sterilised 37, 400 g",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canine-Feline-Sterilised-37,--400-g.jpg-251-3621.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-400-g.html",
	  "description": "Royal Canin Feline Sterilised 37    &amp;#183; Hran&amp;#259; echilibrat&amp;#259; &amp;#537;i complet&amp;#259; special adaptat&amp;#259; nevoilor nutri&amp;#539;ionale ale pisicilor adulte sterlizate, cu v&amp;#226;rsta cuprins&amp;#259; &amp;#238;ntre 1 &amp;#537;i 7 ani  &amp;#183;   Controlul greut&amp;#259;&amp;#539;ii    &amp;#183; Dup&amp;#259; sterilizare, necesarul energetic al pisicii scade. Sterilised 37 ajut&amp;#259; la limitarea riscului de cre&amp;#537;tere &amp;#238;n greutate datorit&amp;#259; con&amp;#539;inutului moderat de gr&amp;#259;simi &amp;#537;i a por&amp;#539;iilor zilnice de hran&amp;#259; atent dozate.  Aparat urinar s&amp;#259;n&amp;#259;tos    &amp;#183; Pisicile sterilizate au o predispozi&amp;#539;ie mai mare c&amp;#259;tre afec&amp;#539;iunile urinare. Sterilised 37 sus&amp;#539;ine s&amp;#259;n&amp;#259;tatea aparatului urinar prin con&amp;#539;inutul echilibrat de minerale.  Con&amp;#539;inut proteic ridicat    &amp;#183; Ajut&amp;#259; la men&amp;#355;inerea masei musculare prin aportul ridicat de proteine.  Un plus de l-carnitin&amp;#259;    &amp;#183; Re&amp;#539;et&amp;#259; &amp;#238;mbog&amp;#259;&amp;#539;it&amp;#259; cu L-Carnitin&amp;#259;, ce ajut&amp;#259; la metabolizarea gr&amp;#259;similor &amp;#537;i men&amp;#539;inerea greuta&amp;#539;ii ideale.  COMPOZI&amp;#354;IE    protein&amp;#259; deshidratat&amp;#259; de pas&amp;#259;re, porumb, izolat proteic vegetal*, fibre vegetale, gr&amp;#259;simi animale, proteine animale hidrolizate, orez, gr&amp;#226;u, pulp&amp;#259; de sfecl&amp;#259;, gluten de porumb, drojdii, minerale, ulei de pe&amp;#351;te, Fructo-Oligo-Zaharide (FOS), ulei de soia.  ADITIVI (per kg):  Aditivi nutri&amp;#355;ionali: Vitamina A: 19000UI, Vitamina D3: 1000UI, E1 (Fier): 31mg, E2 (Iod): 3,1mg, E4 (Cupru): 10mg, E5 (Mangan): 41mg, E6 (Zinc): 122mg, E8 (Seleniu): 0,05mg, L-carnitin&amp;#259;: 100mg- Aditivi tehnologici: Clinoptilolit de origine sedimentar&amp;#259;: 10g- Aditivi zootehnici: Clorur&amp;#259; de amoniu: 5g- Conservan&amp;#355;i- Antioxidan&amp;#355;i.  CONSTITUEN&amp;#354;I ANALITICI:  Proteine: 37%- Gr&amp;#259;simi: 12%- Cenu&amp;#351;&amp;#259;: 8,2%- Celuloz&amp;#259; brut&amp;#259;: 6,2%.  *L.I.P.: protein&amp;#259; selec&amp;#355;ionat&amp;#259; datorit&amp;#259; gradului s&amp;#259;u ridicat de asimilare.  Ghid de hranire:      GREUTATEA PISICII   3 kg   4 kg   5 kg   6 kg   NORMOPONDERAL&amp;#258;               HR&amp;#258;NIRE EXCLUSIV CU CROCHETE   47 g   57 g   67 g   76 g   HR&amp;#258;NIRE MIXT&amp;#258; (HRAN&amp;#258; UMED&amp;#258; + CROCHETE)   1 plic Sterilised + 30 g crochete   1 plic Sterilised + 41 g crochete   1 plic Sterilised + 51 g crochete   1 plic Sterilised + 60 g crochete                  SUPRAPONDERAL&amp;#258;               HR&amp;#258;NIRE EXCLUSIV CU CROCHETE   37 g   46 g   54 g   61 g   HR&amp;#258;NIRE MIXT&amp;#258; (HRAN&amp;#258; UMED&amp;#258; + CROCHETE)   1 plic Sterilised + 21 g crochete   1 plic Sterilised + 29 g crochete   1 plic Sterilised + 37 g crochete   1 plic Sterilised + 44 g crochete",
	  "sku": "ROY-212",
	  "mpn": "ROY-212",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "24.61",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-400-g.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "ROYAL CANIN Feline Care Nutrition Hair&amp;Skin Care, plic hrană umedă pisici, piele și blană, (în sos), 1x85g",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g-399881.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g.html",
	  "description": "&amp;#183; Hran&amp;#259; umed&amp;#259;, echilibrat&amp;#259; &amp;#537;i complet&amp;#259; special adaptat&amp;#259; nevoilor nutri&amp;#539;ionale ale pisicilor adulte, ajut&amp;#259; la men&amp;#355;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#539;ii pielii &amp;#537;i robei (carne m&amp;#259;run&amp;#539;it&amp;#259; &amp;#238;n sos)  &amp;#183;   Suport pentru o piele s&amp;#259;n&amp;#259;toas&amp;#259; &amp;#537;i rob&amp;#259; str&amp;#259;lucitoare    &amp;#183; Ajut&amp;#259; la men&amp;#539;inerea frumuse&amp;#539;ii robei prin aportul de acizi gra&amp;#537;i Omega 3 &amp;#537;i Omega 6.  Men&amp;#539;ine greutatea optim&amp;#259;    &amp;#183; Ajut&amp;#259; la men&amp;#355;inerea greut&amp;#259;&amp;#355;ii optime a pisicilor.  S&amp;#259;n&amp;#259;tatea aparatului urinar    &amp;#183; Ajut&amp;#259; la men&amp;#355;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#355;ii aparatului urinar.  COMPOZI&amp;#354;IE   carne &amp;#351;i produse derivate de origine animal&amp;#259;, cereale, pe&amp;#351;te &amp;#351;i produse derivate din pe&amp;#351;te, uleiuri &amp;#351;i gr&amp;#259;simi, produse derivate de origine vegetal&amp;#259;, extract de proteine vegetale, minerale, zaharuri.  ADITIVI (per kg): Aditivi nutri&amp;#355;ionali:  Vitamina D3: 95UI, E1 (Fier): 10mg, E2 (Iod): 0,34mg, E4 (Cupru): 2,7mg, E5 (Mangan): 3mg, E6 (Zinc): 30mg.  CONSTITUEN&amp;#354;I ANALITICI:  Proteine: 12% - Gr&amp;#259;simi: 3,7% - Cenu&amp;#351;&amp;#259;: 1,3% - Celuloz&amp;#259; brut&amp;#259;: 1,1% - Umiditate: 78% - Acizi gra&amp;#351;i Omega 3: 0,18% - Acizi gra&amp;#351;i Omega 6: 1%.  Ghid de hranire:      GREUTATEA PISICII   Hr&amp;#259;nire exclusiv cu hran&amp;#259; umed&amp;#259; (plicuri/ zi)   Hr&amp;#259;nire mixt&amp;#259; (hran&amp;#259; umed&amp;#259;+crochete*)   3 KG   2   1 plic Intense Beauty + 20 g crochete   4 KG   2+1/2   1 plic Intense Beauty + 29 g crochete   5 KG   2+3/4   1 plic Intense Beauty + 38 g crochete   6 KG   3+1/4   1 plic Intense Beauty + 46 g crochete         *Royal Canin&amp;#174; Hair&amp;Skin Care   Intense Beauty &amp;#238;n Aspic   &amp;#183; Hran&amp;#259; umed&amp;#259;, echilibrat&amp;#259; &amp;#537;i complet&amp;#259; special adaptat&amp;#259; nevoilor nutri&amp;#539;ionale ale pisicilor adulte, ajut&amp;#259; la men&amp;#355;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#539;ii pielii &amp;#537;i robei (carne m&amp;#259;run&amp;#539;it&amp;#259; &amp;#238;n aspic)  &amp;#183;   Suport pentru o piele s&amp;#259;n&amp;#259;toas&amp;#259; &amp;#537;i rob&amp;#259; str&amp;#259;lucitoare    &amp;#183; Ajut&amp;#259; la men&amp;#539;inerea frumuse&amp;#539;ii robei prin aportul de acizi gra&amp;#537;i Omega 3 &amp;#537;i Omega 6.  Men&amp;#539;ine greutatea optim&amp;#259;   &amp;#183; Ajut&amp;#259; la men&amp;#355;inerea greut&amp;#259;&amp;#355;ii optime a pisicilor.  S&amp;#259;n&amp;#259;tatea aparatului urinar   &amp;#183; Ajut&amp;#259; la men&amp;#355;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#355;ii aparatului urinar.  COMPOZI&amp;#538;IE   Carne &amp;#351;i produse derivate de origine animal&amp;#259;, pe&amp;#537;te &amp;#537;i produse derivate din pe&amp;#537;te, cereale, extract de proteine vegetale, uleiuri &amp;#537;i gr&amp;#259;simi, produse derivate de origine vegetal&amp;#259;, minerale, zaharuri.  Aditivi nutri&amp;#539;ionali   Vitamina D3: 100 UI, E1 (Fier): 7 mg, E2 (Iod): 0.23 mg, E4 (Cupru): 1.8 mg, E5 (Mangan): 2.1 mg, E6 (Zinc): 21 mg.  Proteine   10.5% - Gr&amp;#259;simi: 4.0% - Cenu&amp;#537;&amp;#259;: 1.5% - Celuloz&amp;#259; brut&amp;#259;: 1.0% - Umiditate: 81.0% - Acizi gra&amp;#537;i Omega-3: 0.16% - Acizi gra&amp;#537;i Omega-6:     GREUTATEA PISICII   Hr&amp;#259;nire exclusiv cu hran&amp;#259; umed&amp;#259; (plicuri/ zi)   Hr&amp;#259;nire mixt&amp;#259; (hran&amp;#259; umed&amp;#259; + crochete*)   3 KG   2+1/4   1 plic Intense Beauty + 22 g crochete   4 KG   2+3/4   1 plic Intense Beauty + 32 g crochete   5 KG   3+1/4   1 plic Intense Beauty + 40 g crochete   6 KG   3+3/4   1 plic Intense Beauty + 48 g crochete         *Royal Canin&amp;#174; Hair&amp;Skin Care",
	  "sku": "ROY-375",
	  "mpn": "ROY-375",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "7.15",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Purina Cat Chow Pisica Adult cu Pui - 15 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/purina-cat-chow-pisica-adult-cu-pui-15-kg-55-2811.png",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/purina-cat-chow-pisica-adult-cu-pui-15-kg.html",
	  "description": "De ce CAT CHOW?    Din 1926, pisicile au inspirat PURINA&amp;#174; cu comportamentul lor natural incredibil.   Pentru a le ajuta s&amp;#259; r&amp;#259;m&amp;#226;n&amp;#259; extraordinare &amp;#238;n mod natural, am creat CAT CHOW: o re&amp;#539;et&amp;#259; care con&amp;#539;ine proteine de calitate &amp;#537;i ingrediente naturale.   CAT CHOW con&amp;#539;ine &amp;#537;i Naturium&amp;#8482;  - o combina&amp;#539;ie specific&amp;#259; de fibre din surse naturale, precum &amp;#537;i o surs&amp;#259; natural&amp;#259; de prebiotic care &amp;#238;mbun&amp;#259;t&amp;#259;&amp;#539;e&amp;#537;te echilibrul microflorei intestinale &amp;#537;i sus&amp;#539;ine s&amp;#259;n&amp;#259;tatea digestiv&amp;#259; a pisicii. CAT CHOW ofer&amp;#259; o nutri&amp;#539;ie complet&amp;#259; &amp;#537;i echilibrat&amp;#259;, pentru ca pisica ta s&amp;#259; aib&amp;#259; parte de o via&amp;#539;&amp;#259; s&amp;#259;n&amp;#259;toas&amp;#259; &amp;#238;n mod natural.   F&amp;#259;r&amp;#259; arome, coloran&amp;#539;i &amp;#537;i conservan&amp;#539;i artificiali ad&amp;#259;uga&amp;#539;i.   Purina Cat Chow Pisica Adult cu Pui - 15 kg  con&amp;#539;ine vitamina E pentru a sus&amp;#539;ine sistemul imunitar, vitaminele din grupa B pentru a ajuta organismul s&amp;#259; foloseasc&amp;#259; nutrien&amp;#539;ii &amp;#537;i proteine de calitate selectate cu aten&amp;#539;ie, pentru a men&amp;#539;ine masa muscular&amp;#259;. Este un aliment complet &amp;#537;i echilibrat, cu pui, con&amp;#539;in&amp;#226;nd de asemenea NaturiumTM, o combina&amp;#539;ie specific&amp;#259; de fibre naturale care contribuie la buna func&amp;#539;ionare a sistemului digestiv.   Naturium , o combina&amp;#539;ie specific&amp;#259; de fibre din surse naturale. PURINA&amp;#174; CAT CHOW&amp;#174; Naturium &amp;#8482; este o combina&amp;#539;ie specific&amp;#259; de fibre din surse naturale.  Con&amp;#539;ine o surs&amp;#259; natural&amp;#259; de prebiotic, care se dovede&amp;#537;te c&amp;#259; &amp;#238;mbun&amp;#259;t&amp;#259;&amp;#539;e&amp;#537;te echilibrul microflorei intestinale &amp;#537;i sus&amp;#539;ine digestia s&amp;#259;n&amp;#259;toas&amp;#259; a pisoiului t&amp;#259;u, astfel &amp;#238;nc&amp;#226;t s&amp;#259; poat&amp;#259; asimila mai bine alimentele.   Purina Cat Chow , sus&amp;#539;in&amp;#226;nd bun&amp;#259;starea pisicilor din 1926. Din 1926, exper&amp;#539;ii Purina&amp;#174; &amp;#537;i-au sporit cuno&amp;#537;tin&amp;#539;ele despre nevoile naturale ale animalelor de companie pentru a contribui la bun&amp;#259;starea &amp;#537;i s&amp;#259;n&amp;#259;tatea lor general&amp;#259; printr-o alimenta&amp;#539;ie complet&amp;#259;.   Produsele Cat Chow con&amp;#539;in Vitamine E &amp;#537;i B pentru a sprijini s&amp;#259;n&amp;#259;tatea pisicii tale. Cu vitamina E pentru a sus&amp;#539;ine ap&amp;#259;rarea natural&amp;#259; &amp;#537;i cu vitamine B pentru a ajuta pisoiul s&amp;#259; foloseasc&amp;#259; energia eficient.   Alimentele Purina Cat Chow sunt total naturale, f&amp;#259;r&amp;#259; aditivi artificiali. Purina&amp;#174; Cat Chow&amp;#174; a fost formulat cu aten&amp;#539;ie: NU au fost ad&amp;#259;ugate arome artificiale, NU au fost ad&amp;#259;uga&amp;#539;i coloran&amp;#539;i, NU au fost ad&amp;#259;uga&amp;#539;i conservan&amp;#539;i artificiali.   Re&amp;#539;etele Cat Chow Purina con&amp;#539;in proteine selectate de calitate. Re&amp;#539;etele noastre sunt bogate &amp;#238;n surse de pui &amp;#537;i proteine alese special pentru calitatea lor pentru a satisface nevoile naturale ale pisicilor.   Este bogat&amp;#259; &amp;#238;n pui, iar sursele de proteine sunt selectate cu aten&amp;#539;ie pentru calitatea lor pentru a satisface nevoile naturale ale pisicilor. Preg&amp;#259;tite cu grij&amp;#259; cu ingrediente naturale (p&amp;#259;trunjel, spanac, morcovi, cereale integrale, cicoare &amp;#537;i  drojdii) &amp;#238;ntr-o re&amp;#539;et&amp;#259; gustoas&amp;#259; pe care pisicile o prefer&amp;#259; spontan.    Compozi&amp;#539;ie:     cereale (cereale integrale * 45%), subproduse de carne &amp;#537;i animale (20% **), extracte de proteine vegetale, uleiuri &amp;#537;i gr&amp;#259;simi, subproduse de origine vegetal&amp;#259; (2,7%) % pulp&amp;#259; de sfecl&amp;#259; deshidratat&amp;#259;, 0,07% p&amp;#259;trunjel deshidratat echivalent cu 0,4% p&amp;#259;trunjel *), legume * (2% r&amp;#259;d&amp;#259;cin&amp;#259; de cicoare deshidratat&amp;#259;, 0,07% morcovi deshidrata&amp;#539;i echivalent cu 0,4% p&amp;#259;trunjel deshidratat morcovi, 0,07% spanac deshidratat echivalent cu 0,4% spanac), s&amp;#259;ruri minerale, drojdii * (0,3%) * Ingrediente naturale  ** Echivalent cu 40% carne rehidratat&amp;#259; &amp;#537;i subproduse de origine animal&amp;#259;, minimum 14% pui.      Talia pisicii   Cantitate de hrana recomandata (g/zi)   Mica (2-4 kg)   35-70   Medie (4-6 kg)   70-105",
	  "sku": "PUR-13",
	  "mpn": "PUR-13",
	  "brand": {
		"@type": "Brand",
		"name": "PURINA",
		"url": "https://www.petmax.ro/produse/purina"
	  },

	  		"aggregateRating": {
			"@type": "AggregateRating",
			"ratingValue": "5",
			"reviewCount": "14",
			"bestRating": "5",
			"worstRating": "1"
		},
	   			  "review": [
	  	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	   {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Elena Nic"
			},
		  "datePublished": "2025-08-25 13:07:36",
		  "description": "Am mai comandato data si au mancat toate pisicutele fara mofturi...",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Chria"
			},
		  "datePublished": "2025-08-17 21:59:00",
		  "description": "Papa bun.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Pap Iuliana"
			},
		  "datePublished": "2025-08-07 17:20:13",
		  "description": "Foarte multumita de toate produsele achizitionate ! Nimic de reprosat.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Corina Nuta"
			},
		  "datePublished": "2025-03-03 22:03:49",
		  "description": "Mulțumesc Petmax, comanda ambalata bine și livrare prompta. O firma pe care te poți baza mereu.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Mariana Anghel"
			},
		  "datePublished": "2024-11-17 09:56:36",
		  "description": "Un produs foarte savurat de pisicutele mele, 5 la numar.Livrarea foarte rapida.Recomand atat produsul, cat si magazinul!Multumesc, Petmax!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Ionel Sima"
			},
		  "datePublished": "2024-05-24 19:38:35",
		  "description": "Comanda bine împachetată și conforma.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Liciu  Gabriela"
			},
		  "datePublished": "2024-05-01 16:25:42",
		  "description": "Mulțumesc, Pet max...Produs bun ca preț și calitate excelentă.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Anișoara"
			},
		  "datePublished": "2023-12-16 20:16:02",
		  "description": "Produse de calitate, magazin serios și livrare rapidă.Mulțumire maximă: pentru pisici și pentru noi, cei care le îngrijim și iubim.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Mariana"
			},
		  "datePublished": "2023-06-02 22:48:54",
		  "description": "Pisicutele mele sunt super încântare de aceste bobite! Le mănâncă de 1 an de zile si tot le savurează cu plăcere!Super mulțumită!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Mariana"
			},
		  "datePublished": "2023-06-02 22:48:51",
		  "description": "Pisicutele mele sunt super încântare de aceste bobite! Le mănâncă de 1 an de zile si tot le savurează cu plăcere!Super mulțumită!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Gabriela Liciu"
			},
		  "datePublished": "2023-05-07 05:56:33",
		  "description": "Mulțumesc pentru promtitudine și seriozitate.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Cristina Valentina"
			},
		  "datePublished": "2023-04-18 16:59:38",
		  "description": "E foarte bun. Le place pisicilor mele. Iar raportul pret - calitate, pentru care de altfel l-am si luat e excelent. Voi mai cumpara in conditiile astea. Multumesc!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "savina bantas"
			},
		  "datePublished": "2023-02-17 21:05:23",
		  "description": "Sunt mulțumită de produs și de preț. Chiar și pisicuțele mai fitoase le mănâncă.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Cosmin Enache"
			},
		  "datePublished": "2022-06-25 22:45:27",
		  "description": "Gustoase și ieftine",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}	  ],
	  	  "offers": {
		"@type": "Offer",
		"price": "203.65",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/purina-cat-chow-pisica-adult-cu-pui-15-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Feline Digestive Care, 10 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-feline-digestive-care-10-kg-065339.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-digestive-care-10-kg.html",
	  "description": "Royal Canin Feline Digestive Care  este o hran&amp;#259; echilibrat&amp;#259; &amp;#537;i complet&amp;#259; special adaptat&amp;#259; nevoilor nutri&amp;#539;ionale ale pisicilor adulte,cu v&amp;#226;rsta cuprins&amp;#259; &amp;#238;ntre 1 &amp;#537;i 7 ani, ajut&amp;#259; la men&amp;#355;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#355;ii sistemului digestiv.      SENSIBILITATE DIGESTIV&amp;#258;?       Un stomac ori un tract digestiv sensibil poate genera apari&amp;#539;ia fecalelor moi, posibil indicator al unei digestii precare. &amp;#206;n plus, &amp;#238;nghi&amp;#539;irea hranei f&amp;#259;r&amp;#259; a fi mestecat&amp;#259; suficient poate provoca regurgitarea.      DIGESTIVE CARE  DIGESTIVE CARE  este o formul&amp;#259; nutri&amp;#539;ional&amp;#259; echilibrat&amp;#259; cu precizie, pentru a sus&amp;#539;ine s&amp;#259;n&amp;#259;tatea &amp;#537;i confortul tractului digestiv.  Ac&amp;#539;iune dubl&amp;#259;: U&amp;#537;or de digerat: Re&amp;#539;eta DIGESTIVE CARE con&amp;#539;ine proteine cu un grad ridicat de digestibilitate (L.I.P.*). Are la baz&amp;#259; un mix de prebiotice (Fructo- Oligo-Zaharide - FOS) &amp;#537;i fibre (inclusiv Psyllium) ce men&amp;#539;in echilibrul florei intestinale &amp;#537;i regleaz&amp;#259; tranzitul intestinal. *L.I.P. : Protein&amp;#259; selec&amp;#355;ionat&amp;#259; datorit&amp;#259; gradului s&amp;#259;u ridicat de asimilare (mai mare de 90%) &amp;#537;i pentru rolul s&amp;#259;u &amp;#238;n men&amp;#539;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#539;ii digestive &amp;#537;i a calit&amp;#259;&amp;#539;ii fecalelor.  Stimuleaz&amp;#259; mastica&amp;#539;ia &amp;#537;i &amp;#238;ncetine&amp;#537;te ritmul de ingerare: Forma inelar &amp;#351;i textura unic&amp;#259; ale crochetelor &amp;#238;ncurajeaz&amp;#259; mastica&amp;#355;ia &amp;#351;i &amp;#238;ncetinesc ritmul de ingestie. O mastica&amp;#355;ie prelungit&amp;#259; reduce riscul apari&amp;#355;iei regurgit&amp;#259;rii &amp;#351;i u&amp;#537;ureaz&amp;#259; digestia hranei.      REZULTATE DOVEDITE   Dup&amp;#259; 10 zile de administrare exclusiv&amp;#259; a produsului DIGESTIVE CARE: reducerea cu 49% * a volumului materiilor fecale, datorit&amp;#259; digestiei &amp;#238;mbun&amp;#259;t&amp;#259;&amp;#539;ite &amp;#537;i a cre&amp;#537;terii absorb&amp;#539;iei nutrimentelor. * Studiu intern Royal Canin, 2014 - Comparat cu o hran&amp;#259; de &amp;#238;ntre&amp;#539;inere dedicat&amp;#259; pisicilor adulte.      S&amp;#258;N&amp;#258;TATEA ARARATULUI URINAR   Re&amp;#539;eta con&amp;#539;ine un aport echilibrat de minerale, pentru a proteja s&amp;#259;n&amp;#259;tatea tractului urinar.      COMPOZI&amp;#354;IE:  izolat proteic vegetal*, faina de grau, faina de pe&amp;#351;te, orez, grasimi animale, proteina deshidratata de pasare, proteine animale hidrolizate, gluten de porumb, faina de porumb, fibre vegetale, pulpa de cicoare, minerale, ulei de soia, ulei de pe&amp;#351;te, Fructo-Oligo-Zaharide (0,3%) (FOS), tegumente &amp;#351;i semin&amp;#355;e de Psyllium (0,2%).        ADITIVI (per kg):       Aditivi nutri&amp;#355;ionali:  Vitamina A: 18000UI, Vitamina D3: 900UI, E1 (Fier): 42mg, E2 (Iod): 4,2mg, E4 (Cupru): 13mg, E5 (Mangan): 54mg, E6 (Zinc): 114mg      Aditivi tehnologici:  Clinoptilolit de origine sedimentara: 10g - Conservan&amp;#355;i- Antioxidan&amp;#355;i.      CONSTITUENTI ANALITICI:  Proteine: 38%- Grasimi: 15%- Cenu&amp;#351;a: 7,8%- Celuloza bruta: 2,4%.      *L.I.P.: proteina selec&amp;#355;ionata datorita gradului sau ridicat de asimilare.      GREUTATEA PISICII   3 kg   4 kg   5 kg   6 kg   NORMOPONDERALa   43 g   53 g   62 g   70 g   SUPRAPONDERALa   34 g   42 g   49 g",
	  "sku": "ROY-194",
	  "mpn": "ROY-194",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "376.44",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-digestive-care-10-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Hair &amp; Skin Care, 2 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-hair-skin-care-2-kg-351071.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-hair-skin-care-2-kg.html",
	  "description": "Royal Canin Feline Hair &amp; Skin Care  este o hran&amp;#259; echilibrat&amp;#259; &amp;#537;i complet&amp;#259; special adaptat&amp;#259; nevoilor nutri&amp;#539;ionale ale pisicilor adulte, cu v&amp;#226;rsta peste 1 an, ajut&amp;#259; men&amp;#355;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#355;ii pielii &amp;#351;i bl&amp;#259;nii.   Celulele epiteliale sunt &amp;#238;nnoite &amp;#238;n mod constant &amp;#537;i au un necesar nutri&amp;#539;ional considerabil. Unele pisici au pielea sensibil&amp;#259;, fapt ce se manifest&amp;#259; vizibil la nivelul robei ce se afl&amp;#259; &amp;#238;n stare deteriorat&amp;#259;. Toate acestea pot fi &amp;#238;mbun&amp;#259;t&amp;#259;&amp;#539;ite prin men&amp;#539;inerea unui echilibru nutri&amp;#539;ional.      MEN&amp;#538;INE S&amp;#258;N&amp;#258;TATEA PIELII &amp;#536;I BLANII  HAIR &amp; SKIN CARE  este o formul&amp;#259; nutri&amp;#539;ional&amp;#259; echilibrat&amp;#259; cu precizie, ce ajut&amp;#259; la men&amp;#539;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#539;ii pielii &amp;#537;i a robei. Re&amp;#539;et&amp;#259; exclusiv&amp;#259; ce con&amp;#539;ine: &amp;#8226; Un con&amp;#539;inut optim, perfect echilibrat de nutrimente, ce include un complex exclusiv de aminoacizi &amp;#537;i vitamina B, cu rol &amp;#238;n sus&amp;#539;inerea rolului de barier&amp;#259; natural&amp;#259; al pielii. &amp;#8226; Proteine de foarte bun&amp;#259; calitate &amp;#537;i aminoacizi specifici ce stimuleaz&amp;#259; regenerarea epitelial&amp;#259; &amp;#537;i cre&amp;#537;terea s&amp;#259;n&amp;#259;toas&amp;#259; a p&amp;#259;rului. &amp;#8226; Acizi gra&amp;#537;i Omega 6 &amp;#537;i Omega 3, cunoscu&amp;#539;i pentru efectele benefice asupra pielii &amp;#537;i a firului de p&amp;#259;r.     REZULTATE DOVEDITE   Prin administrarea exclusiv&amp;#259; a produsului HAIR &amp; SKIN CARE timp de 21 de zile, se pot observa &amp;#238;mbun&amp;#259;t&amp;#259;&amp;#539;iri vizibile ale aspectului pielii &amp;#537;i robei. *Studiu intern Royal Canin, 2006      S&amp;#258;N&amp;#258;TATEA TRACTULUI URINAR   Re&amp;#539;eta con&amp;#539;ine un aport echilibrat de minerale, pentru a proteja s&amp;#259;n&amp;#259;tatea tractului urinar.      COMPOZI&amp;#354;IE:  proteina deshidratata de pasare, grasimi animale, izolat proteic vegetal*, orez, fibre vegetale, porumb, proteine animale hidrolizate, grau, drojdii, faina de porumb, gluten de porumb, pulpa de sfecla, ulei de soia, ulei de pe&amp;#351;te, minerale, ulei de Borago Officinalis, extract de galbenele (sursa de luteina).        ADITIVI (per kg):       Aditivi nutri&amp;#355;ionali:  Vitamina A: 26000UI, Vitamina D3: 700UI, E1 (Fier): 37mg, E2 (Iod): 3,7mg, E4 (Cupru): 11mg, E5 (Mangan): 48mg, E6 (Zinc): 102mg, E8 (Seleniu): 0,06mg- Conservan&amp;#355;i- Antioxidan&amp;#355;i.      CONSTITUENTI ANALITICI:  Proteine: 33%- Grasimi: 22%- Cenu&amp;#351;a: 6,9%- Celuloza bruta: 5%- Per kg: Acizi gra&amp;#351;i Omega 3: 11,5g- Acizi gra&amp;#351;i Omega 6: 52,9g.      *L.I.P.: proteina selec&amp;#355;ionata datorita gradului sau ridicat de asimilare.      GREUTATEA PISICII   3 kg   4 kg   5 kg   6 kg   NORMOPONDERALa   41 g   50 g   59 g   67 g   SUPRAPONDERALa   33 g   40 g   47 g",
	  "sku": "ROY-245",
	  "mpn": "ROY-245",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "132.68",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-hair-skin-care-2-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Brit Care Cat Fillets in Gravy With Savory Salmon 85 g",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/brit-care-cat-fillets-in-gravy-choise-chicken-85-g-copie-169643.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-with-savory-salmon-85-g.html",
	  "description": "Brit Care Cat Fillets in Gravy cu Somon, 85 g  este o hrana umeda super premium pentru pisici adulte cu carne delicioasa de somon, imbogatita cu catina.   Dieta felinei trebuie să fie diversă, gustoasă și, mai ales, sănătoasă. Pliculetele delicioase Brit Care servesc at&amp;acirc;t ca aliment complet, c&amp;acirc;t și ca un plus de varietate și aromă pe langa hrana uscata. Sunt potrivite &amp;icirc;n special pentru pisici foarte mofturoase sau pisici o dieta alimentara problematic. Aportul de cătină și nazturtiu ajută la prevenirea bolilor tractului urinar.  Caracteristici:    - Hrana umeda fara cereale  - 85% carne &amp;icirc;n fileuri  - Arome deosebite  - Antioxidanți naturali: extract de rozmarin  Compoziție:  file cu 85% carne (62% pui, 15% ficat, 8% somon), bulion, 1% cătină, 0,5% nasturtiu, minerale, amidon de mazăre.  Ingrediente analitice:  proteine brute 8,0%, grăsimi brute 4,0%, fibre brute 0,5%, cenușă brută 2,0%, umiditate 82,0%, calciu 0,25%, fosfor 0,2%, sodiu 0,3%.  Compoziție nutritivă:  vitamina D3 (E671) 250 UI, vitamina E (3a700) 150 mg, biotină (3a880) 0,5 mg, zinc (3b606) 12 mg, mangan (3b502) 3 mg, fier (3b103) 10 mg, cupru (3b405) ) 0,4 mg, iod (3b201) 0,7 mg, taurină (3a370) 500 mg, L-metionină (3c305) 2 000 mg.  Energie metabolizabilă:  810 kcal / kg",
	  "sku": "BRI-79",
	  "mpn": "BRI-79",
	  "brand": {
		"@type": "Brand",
		"name": "Brit",
		"url": "https://www.petmax.ro/produse/brit"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "5.36",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-with-savory-salmon-85-g.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Parakill 5 ml (100 picaturi)",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/parakill-5-ml-100-picaturi-323-500x500.jpg-92-6694.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/parakill-5-ml-100-picaturi.html",
	  "description": "COMPOZI&amp;#354;IE   Substan&amp;#355;a activ&amp;#259; : Fipronil 200 mg / ml  Excipien&amp;#539;i (alcool etilic, tween 80, PVPK 30, propilen glicol) ad 1 ml      AC&amp;#354;IUNE FARMACOLOGIC&amp;#258;   Produsul Parakill este pe baz&amp;#259; de fipronil, un insecticid cu spectru larg din clasa fenil pyrazol.  Fipronilul blocheaz&amp;#259; sinapsele la nivelul sistemului nervos central al parazi&amp;#355;ilor. Aceasta cauzeaz&amp;#259; o hiperexcitare a nervilor &amp;#351;i mu&amp;#351;chilor insectelor, provoc&amp;#226;nd moartea acestora.      SPECII &amp;#354;INT&amp;#258;   C&amp;#226;ini &amp;#351;i pisici      INDICA&amp;#354;II   Prevenirea &amp;#537;i combaterea parazi&amp;#539;ilor externi (c&amp;#259;pu&amp;#537;e, purici, p&amp;#259;duchi), la c&amp;#226;ini &amp;#537;i pisici:  &amp;#8211; c&amp;#259;pu&amp;#537;e:  Ixodes ricinus, Rhipicephalus bursa, Dermacentor marginatus, D. reticulatus, Haemophysalis punctata   &amp;#8211; purici:  Ctenocephalides canic, C. felix, Pulex irritans   &amp;#8211; p&amp;#259;duchi : Tricodechtes canis, Felicola subrostrata       CONTRAINDICA&amp;#354;II    Nu se administreaz&amp;#259; la animalele mai mici de 6 s&amp;#259;pt&amp;#259;m&amp;#226;ni, debile, b&amp;#259;tr&amp;#226;ne sau alergice la medicament.      REAC&amp;#354;II ADVERSE   Poate s&amp;#259; apar&amp;#259; o saliva&amp;#355;ie abundent&amp;#259; care se remite &amp;#238;n scurt timp. Rar, pot ap&amp;#259;rea: reac&amp;#539;ii cutanate trec&amp;#259;toare la locul aplic&amp;#259;rii, decolor&amp;#259;ri ale pielii, alopecie local&amp;#259;, prurit, eritem sau prurit generalizat &amp;#537;i alopecie.      MOD DE ADMINISTRARE   Topic, pour &amp;#8211; on.  Doza utilizat&amp;#259; este de: 1 pic&amp;#259;tur&amp;#259; / 1 kg greutate corporal&amp;#259;.  Produsul se aplic&amp;#259; la nivelul cefei animalului, &amp;#238;n zona &amp;#238;n care nu se poate linge. Acesta este activ circa 4 s&amp;#259;pt&amp;#259;m&amp;#226;ni. Repetarea tratamentului se face numai &amp;#238;n caz de nevoie peste acest interval.  Simultan cu tratarea animalului este obligatorie deparazitarea ad&amp;#259;postului, pentru a preveni reinfestarea animalului cu parazi&amp;#355;i.      ATEN&amp;#354;ION&amp;#258;RI   Produsul se aplic&amp;#259; pe piele, la nivelul cefei animalului. Dac&amp;#259; trebuie aplicat&amp;#259; o cantitate mai mare de produs, acesta se va aplica in mai multe puncte &amp;#238;n aceea&amp;#351;i zon&amp;#259;. Imediat dup&amp;#259; aplicarea tratamentului, animalele vor fi ferite de ploaie.  A se evita contactul cu ochii animalului &amp;#351;i ai operatorului.  Sp&amp;#259;la&amp;#355;i m&amp;#226;inile dup&amp;#259; folosirea produsului.  Agita&amp;#355;i flaconul &amp;#238;nainte de folosire!      TIMP DE A&amp;#350;TEPTARE   Nu este cazul.",
	  "sku": "ROM-21",
	  "mpn": "ROM-21",
	  "brand": {
		"@type": "Brand",
		"name": "Romvac",
		"url": "https://www.petmax.ro/produse/romvac"
	  },

	  		"aggregateRating": {
			"@type": "AggregateRating",
			"ratingValue": "4",
			"reviewCount": "9",
			"bestRating": "5",
			"worstRating": "1"
		},
	   			  "review": [
	  	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	  
	  	   {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "George-Alin Togoie"
			},
		  "datePublished": "2025-08-12 20:57:45",
		  "description": "L-am folosit pe 2 catei, unul de talie  mare si unul micut, dupa utilizarea picaturilor pe cel mare, dupa 24 ore nu mai avea purici dar in schimb cel mic inca ii avea, nu isi facuse efectul chiar daca am pus cu o picatura mai mult decat era indicat.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "3",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Radu Fabian"
			},
		  "datePublished": "2024-08-27 19:33:31",
		  "description": "Aplicat corespunzător, conform instrucțiunilor și în timpul specificat chiar dă rezultate!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Cirstoiu Adriana"
			},
		  "datePublished": "2024-05-27 10:06:03",
		  "description": "Sunt foarte mulțumită de Parakill,o sa folosesc mereu pt pisicuta mea acest tip de picături.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Silvia Huzum"
			},
		  "datePublished": "2024-05-05 13:32:55",
		  "description": "Din păcate, nu are efecte absolut deloc!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "2",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "LAURETIU"
			},
		  "datePublished": "2024-04-01 09:08:53",
		  "description": "Folosesc de 10 ani pe un lup alb si nu am avut nici o problema .O singura data ,intr.o iarna ,nu i.am dat si a facut babesioza .Trebuie dat un pic mai mult decat recomanda si garantat nu aveti probleme .",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Broască Dumitru"
			},
		  "datePublished": "2023-08-14 22:22:36",
		  "description": "Este extrem de bun pt combaterea puricilor și a căpușelor,aveam un câine găsit plin de capuse,am administrat corespunzător parakil și a scăpat de capuse și pureci,efectiv nu îmi venea sa cred,era plin de capuse,la ochii,urechi coada,f bun recomand",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Szigyarto Ladislau"
			},
		  "datePublished": "2023-05-26 14:14:34",
		  "description": "Nu afectează cu nimic căpușele.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "1",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Claudia Nicolaie"
			},
		  "datePublished": "2023-05-01 12:11:52",
		  "description": "Livrare rapida, preturi bune. Recomand",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Voicu bogdan"
			},
		  "datePublished": "2022-08-24 22:59:50",
		  "description": "Extraordinar de bun. L.am folosit pe niște pui de câine infestați de purici i.qm dat dimineață cu o picătură și seara când am venit de la muncă nu mai aveau un purice nu mi.a venit sa cred excelent",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}	  ],
	  	  "offers": {
		"@type": "Offer",
		"price": "60.08",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/parakill-5-ml-100-picaturi.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Equilibrio Cats Adult pisici castrate, 7.5 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/taste-of-the-wild-lowland-creek-feline-6-6-kg-copie-1697-3701.png",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/equilibrio-cats-adult-pisici-castrate-7-5-kg.html",
	  "description": "Hrana Uscata pentru Pisici Equilibrio Cats Adult Castrate reprezinta o alimentatie completa pentru pisicile sterilizate, cu varsta intre 1 si 7 ani.",
	  "sku": "EQU-4",
	  "mpn": "EQU-4",
	  "brand": {
		"@type": "Brand",
		"name": "Equilibrio",
		"url": "https://www.petmax.ro/produse/equilibrio"
	  },

	  		"aggregateRating": {
			"@type": "AggregateRating",
			"ratingValue": "4.7",
			"reviewCount": "3",
			"bestRating": "5",
			"worstRating": "1"
		},
	   			  "review": [
	  	  	  
	  	  
	  	  
	  	   {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Gheorghe Andrei"
			},
		  "datePublished": "2024-07-15 07:05:18",
		  "description": "Trimitere și livrare rapidă.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "CIPRIAN IONESCU"
			},
		  "datePublished": "2024-04-06 04:35:55",
		  "description": "Hrană acceptată de către pisicile mele SENIOR, chiar încântate aș zice, iar după ce ani de zile au fost hrănite cu mai toată gama de la JOSERA, dar și în urma problemelor gastrointestinale avute, unde mai tot ce mâncau, la scurt timp urmau să regurgiteze prin vomă ad-hoc, fără a avea semne vizibile de apatie sau alte forme de disconfort, am incercat câte ceva de la ADVANCED, la fel destinată celor castrate, cât și pentru eliminarea parului în exces asimilat (crezând că la baza celor mai sus menționate acesta ar putea fi cauzalitatea - opinia medicilor la care am apelat fiind împărțită) am decis să încerc o perioadă și EQUILIBRIO, până acum fiind practic cea mai bună alegere...Recomand cu încredere!",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Ale"
			},
		  "datePublished": "2024-01-20 13:41:32",
		  "description": "Este o mâncare destul de ok la ingrediente si accesibila la preț. Coletul ajunge destul de repede, in maxim 5 zile",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "4",
			"worstRating": "1"
		  }
		}	  ],
	  	  "offers": {
		"@type": "Offer",
		"price": "191.90",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/equilibrio-cats-adult-pisici-castrate-7-5-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin British Shorthair Adult hrana umeda pisica (in sos), 1 x 85 g",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g-774082.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g.html",
	  "description": "&amp;#183; Hran&amp;#259; umed&amp;#259; complet&amp;#259; adaptat&amp;#259; nevoilor nutri&amp;#539;ionale specifice ale pisicii adulte din rasa British Shorthair, cu v&amp;#226;rsta peste 12 luni (carne m&amp;#259;run&amp;#539;it&amp;#259; &amp;#238;n sos)  &amp;#183;  Aport caloric moderat   &amp;#183; Con&amp;#539;inutul caloric este adaptat nevoilor energetice ale acestei pisici, pentru un management eficient al greut&amp;#259;&amp;#539;ii corporale.  Aparat urinar s&amp;#259;n&amp;#259;tos   &amp;#183; Aportul echilibrat de minerale ajut&amp;#259; la men&amp;#539;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#539;ii aparatului urinar.  Piele s&amp;#259;n&amp;#259;toas&amp;#259; &amp;#537;i rob&amp;#259; str&amp;#259;lucitoare  &amp;#183; Ajut&amp;#259; la men&amp;#539;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#539;ii pielii &amp;#537;i a firului de p&amp;#259;r prin aportul de nutrimente speciale.     COMPOZI&amp;#354;IE    carne &amp;#351;i produse derivate de origine animal&amp;#259;, cereale, pe&amp;#351;te &amp;#351;i produse derivate din pe&amp;#351;te, extracte de proteine vegetale, uleiuri &amp;#351;i gr&amp;#259;simi, produse derivate de origine vegetal&amp;#259;, minerale, zaharuri.  ADITIVI (per kg): Aditivi nutri&amp;#355;ionali:  Vitamina D3: 260 UI, E1 (Fier): 8mg, E2 (Iod): 0,33mg, E4 (Cupru): 2,6mg, E5 (Mangan): 2,5mg, E6 (Zinc): 25mg.  CONSTITUEN&amp;#354;I ANALITICI:  Proteine: 9% - Gr&amp;#259;simi: 3,2% - Cenu&amp;#351;&amp;#259;: 1,2% - Celuloz&amp;#259; brut&amp;#259;: 0,8% - Umiditate: 81%.  Ghid de hranire:      GREUTATEA PISICII   Exclusiv plicuri British Shorthair Adult (num&amp;#259;r plicuri/ zi)   Hr&amp;#259;nire mixt&amp;#259; (crochete + hran&amp;#259; umed&amp;#259;)   4 KG   2+3/4   1 plic British Shorthair Adult + 33 g crochete   5 KG   3+1/4   1 plic British Shorthair Adult + 42 g crochete   6 KG   3+3/4   1 plic British Shorthair Adult + 51 g crochete   7 KG   4   1 plic British Shorthair Adult + 59 g crochete",
	  "sku": "ROY-369",
	  "mpn": "ROY-369",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "5.51",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Urinary Care, 10 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-urinary-care-10-kg-745160.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-urinary-care-10-kg.html",
	  "description": "Royal Canin Urinary Care    ROYAL CANIN&amp;#174; URINARY CARE  este o formula  de hrana uscata special conceputa pentru pisici adulte, ce ajuta la mentinerea sanatatii tractului urinar.       Beneficiile hranirii cu ROYAL CANIN&amp;#174; URINARY CARE:    Ajuta la mentinerea echilibrului mineral urinar sanatos si a concentratiei urinei in parametrii optimi, prin controlarea nivelului de minerale si reducerea pH-ului urinar   Ajuta la crearea unui mediu mai putin favorabil formarii cristalelor urinare   De 2x mai multa eficacitate in ingrijirea tractului urinar inferior, dupa 10 zile de hranire exclusiva cu produsul URINARY CARE   ROYAL CANIN&amp;#174; Urinary Care  este o formula exclusiva care mentine concentratia optima a urinei prin reglarea echilibrului mineralelor si pastrarea unui pH urinar scazut, ceea ce are ca rezultat o urina mai putin concentrata.   ROYAL CANIN&amp;#174; Urinary Care  asigura un pH urinar scazut si un echilibru ideal al mineralelor care, alaturi de continutul ridicat de proteine si nivelul optim de vitamine, fac din aceasta formula hrana ideala pentru pisica dumneavoastra.   Sanatatea urinara este un element esential pentru bunastarea pisicilor, de aceea este important sa va adresati medicului veterinar pentru o evaluare a acesteia  si sa ajutati la mentinerea unei conditii optime de sanatate a pisicii si din acest punct de vedere conform sfaturilor medicului (inclusiv in ceea ce priveste tipul de hrana pe care o oferiti pisicii dumneavoastra), sprijinind astfel functia urinara corespunzatoare si consumul nutritional adecvat.   Compozitia acestor crochete uscate include proteine de pasare, izolat proteic vegetal, orez, grau, fibre vegetale, ulei de soia, ulei de peste, extract de galbenele (sursa de luteina), avand nu doar un nivel optim de nutrienti, ci fiind totodata si foarte palatabila si oferind astfel un dublu beneficiu.   Comparativ cu o formula nutritionala uzuala, s-a demonstrat clinic ca in doar 10 zile de utilizare formula nutritionala  ROYAL CANIN&amp;#174; Urinary Care  este de doua ori mai eficienta in protejarea sanatatii tractului urinar inferior.   Pentru a raspunde preferintelor individuale ale fiecarei pisici, reteta ROYAL CANIN&amp;#174; Urinary Care este disponibila si in format umed in sos delicios. Daca aveti in vedere hranirea mixta, nu trebuie decat sa urmati recomandarile noastre de hranire pentru a va asigura ca pisica dumneavoastra primeste mixul precis de hrana umeda si uscata pentru beneficii optime.   COMPOZI&amp;#354;IE:  proteina deshidratata de pasare, porumb, izolat proteic vegetal*, orez, grau, grasimi animale, fibre vegetale, gluten de porumb, proteine animale hidrolizate, faina de porumb, minerale, pulpa de sfecla, drojdii, ulei de soia, ulei de pe&amp;#351;te, extract de galbenele (sursa de luteina).        ADITIVI (per kg):    Aditivi nutri&amp;#355;ionali:  Vitamina A: 20500UI, Vitamina D3: 700UI, E1 (Fier): 40mg, E2 (Iod): 4mg, E4 (Cupru): 12mg, E5 (Mangan): 52mg, E6 (Zinc): 109mg, E8 (Seleniu): 0,07mg- Conservan&amp;#355;i- Antioxidan&amp;#355;i.   CONSTITUENTI ANALITICI:  Proteine: 33%- Grasimi: 13%- Cenu&amp;#351;a: 6,6%- Celuloza bruta: 5%.   *L.I.P.: proteina selec&amp;#355;ionata datorita gradului sau ridicat de asimilare.  Ghid de hranire:    GREUTATEA PISICII   3 kg   4 kg   5 kg   6 kg   NORMOPONDERALa   45 g   55 g   65 g   74 g   SUPRAPONDERALa   36 g   44 g   52 g   59 g",
	  "sku": "ROY-229",
	  "mpn": "ROY-229",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "376.44",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-urinary-care-10-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Exigent Savour, 2 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-exigent-savour-400-g-copie-1483-3971.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-exigent-savour-2-kg.html",
	  "description": "ROYAL CANIN&amp;#174; Exigent Savour Adult  este o formula de hrana uscata conceputa special pentru a raspunde cerintelor nutritionale ale pisicii adulte, cu varsta de peste 12 luni, ce are un apetit capricios si preferinta pentru savoare.   Benficiile hranirii cu ROYAL CANIN&amp;#174; Exigent Savour Adult:    Avand doua tipuri de crochete cu forme, compozitii si texturi diferite, satisface preferinta pentru savoare a pisicilor cu apetit capricios   Ajuta la mentinerea greutatii optime   Sustine sanatatea aparatului urinar   Unele pisici au un apetit capricios si pot sa refuze hrana pe care le-o oferiti. Totusi, acest comportament nu este o caracteristica innascuta a pisicilor, prin urmare poate fi corectat prin selectarea unei  formule care nu are doar un  aport optim de nutrienti, ci este si apetisanta pentru pisica.   ROYAL CANIN&amp;#174; Exigent Savour  este special conceputa pentru a raspunde acestor cerinte. Unele pisici  prezinta comportament capricios fata de hrana si sunt atrase de diversitatea din castron. Pentru a stimula preferinta naturala a pisicii, Savour Exigent contine doua tipuri de crochete mixate sinergic, fiecare avand o formula si textura diferite, pentru a amplifica senzatia de savoare chiar si pentru cele mai  capricioase pisici.   Deoarece textura este un factor determinant major in preferintele  fata de hrana ale pisicii, crochetele produsului Savour Exigent sunt atat apetisante, cat si usor de digerat, pentru a stimula si mai mult preferintele naturale ale pisicii dumneavoastra.   Mai mult, aportul energetic special adaptat al  formule nutritionale ROYAL CANIN&amp;#174; Exigent Savour ajuta la mentinerea greutatii corporale ideale a pisicii adulte.   Recomandata atat pisicilor care traiesc la interior, cat si celor de  exterior, formula nutritionala ROYAL CANIN&amp;#174; Exigent Savour va continua sa satisfaca  apetitul pisicii si sa ii asigure toti nutrientii de care are nevoie pentru a ramane activa si sanatoasa.    COMPOZITIE    porumb, proteina deshidratata de pasare, orez, izolat proteic vegetal*, grasimi animale, gluten de porumb, proteine animale hidrolizate, fibre vegetale, drojdii, minerale, pulpa de sfecla, ulei de soia, Fructo-Oligo-Zaharide (FOS), ulei de Borago Officinalis.      ADITIVI (per kg):  Aditivi nutritionali: Vitamina A: 14500UI, Vitamina D3: 800UI, E1 (Fier): 37mg, E2 (Iod): 3,7mg, E4 (Cupru): 11mg, E5 (Mangan): 48mg, E6 (Zinc): 143mg, E8 (Seleniu): 0,08mg- Aditivi tehnologici: Clinoptilolit de origine sedimentara: 5g- Aditivi zootehnici: Clorura de amoniu: 5g- Conservanti - Antioxidanti.      CONSTITUENTI ANALITICI:  Proteine: 33%- Grasimi: 16%- Cenusa: 7,2%- Celuloza bruta: 3,1%.      *L.I.P.: proteina selectionata datorita gradului sau ridicat de asimilare.      Ghid de hranire:           GREUTATEA PISICII   3 kg   4 kg   5 kg   6 kg   SUBPONDERALA   51 g   63 g   74 g   -   NORMOPONDERALA   43 g   53 g   62 g   70 g   SUPRAPONDERALA   -   42 g   49 g   56 g",
	  "sku": "ROY-200",
	  "mpn": "ROY-200",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "110.05",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-exigent-savour-2-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Cherie Adult Urinary Cat Pui in Sos de Dovleac 80 g",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/cherie-adult-urinary-cat-ton-cu-morcovi-in-sos-copie-176413.png",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/cherie-adult-urinary-cat-pui-in-sos-de-dovleac.html",
	  "description": "Pui alb suculent cu felii de dovleac in sosul special Cherie   Conservele Cherie sunt imbogatite cu clorura de amoniu pentru a mentine nivelul ph-ului din urina sub 6,8, pentru ca pisicile cu boli cronice de rinichi sa o poata manca.  Nu provoaca reactii alergice chiar si la cele mai sensibile pisici. Fara cereale, grau,  porumb, soia si gluten.  Ajuta pisica sa isi mentina un sistem urinar sanatos si functional.  Nutritie 100% completa si echilibrata  Produsele sunt conforme cu standardele nutritionale AAFCO  PH tinta al urinei &lt; 6.8  Grain &amp; Gluten free  Fara cereale, grau, porumb, soia si gluten  Carne de pui fara hormoni de crestere  Gatit la aburi  Unul dintre cele mai bune si sanatoase moduri de a gati pentru a pastra nutrientii naturali  Taurina &amp;#8211; un aminoacid esential necesar tuturor pisicilor, a fost adaugata tututor conservelor Ch&amp;#233;rie Complete &amp; Balanced.  Materiile prime folosite pentru fiecare conserve sunt curatate, ambalate si finisate &amp;#238;n 2 ore pentru a mentine prospetimea alimentelor. Acesta este unul dintre motivele cheie pentru care Ch&amp;#233;rie este o mancare atat de gustoasa indragita de pisici.  Ingrediente:  apa, pui 31,00%, dovleac 4,20%, ulei de soia, amidon de tapioca, fosfat tricalcic, clorura de sodiu, clorura de potasiu.  Aditivi nutritivi:  vitamina A 15.800 UI/kg, vitamina D3 236 UI/kg, vitamina E 48,9 UI/kg,  clorura de colina 1.085 mg/kg, taurina 592,9 mg/kg, vitamina B1 35,4 mg/kg, niacina 21,2 mg/kg, vitamina B12 7,2 mg/kg, vitamina B6 2,3 mg/kg, d-pantotenat de calciu 1,7 mg/kg,  vitamina B2 1,4 mg/kg, acid folic 0,75 mg/kg, biotina 0,02 mg/kg, fier 17 mg/kg  (complex fier-glicina), zinc 16 mg/kg (complex zinc-glicina), mangan 1, 6 mg/kg  (complex mangan-glicina), cupru 1,1 mg/kg (complex cupru-glicina), iod 0,8 mg/kg  (Iodura de potasiu).",
	  "sku": "CHERI-6",
	  "mpn": "CHERI-6",
	  "brand": {
		"@type": "Brand",
		"name": "Cherie",
		"url": "https://www.petmax.ro/produse/cherie"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "8.04",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/cherie-adult-urinary-cat-pui-in-sos-de-dovleac.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Hrana Uscata Completa pentru Pisici adulte, Zaza, Peste, 1 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/hrana-uscata-completa-pentru-pisici-adulte-zaza-vita-1-kg-copie-106083.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/hrana-uscata-completa-pentru-pisici-adulte-zaza-peste-1-kg.html",
	  "description": "Hran&amp;#259; uscat&amp;#259; complet&amp;#259;, cu peste, pentru pisici adulte    Num&amp;#259;r de lot, a se consuma de preferin&amp;#539;&amp;#259; &amp;#238;nainte de (ZZ/LL/AAAA): vezi pe ambalaj      Compozi&amp;#539;ie:  cereale, carne &amp;#537;i derivate de origine animal&amp;#259; (4% vit&amp;#259;), derivate de origine vegetal&amp;#259;, pe&amp;#537;te &amp;#537;i derivate din pe&amp;#537;te, uleiuri &amp;#537;i gr&amp;#259;simi, minerale.   Constituen&amp;#539;i analitici:  protein&amp;#259; brut&amp;#259; 30%, gr&amp;#259;simi brute 10%, cenu&amp;#537;&amp;#259; brut&amp;#259; 9%, celuloz&amp;#259; brut&amp;#259; 3%, umiditate max. 6%.   Aditivi nutri&amp;#539;ionali/kg:  Vitamina A - 12000 UI, Vitamina D3 - 1350 UI, Taurin&amp;#259; 1000 mg, Zinc (sulfat de zinc monohidrat) 125 mg, Vitamina E - 105 mg, Mangan (oxid de mangan) 41 mg, Cupru (sulfat de cupru pentahidrat) 12 mg, Iod (iodat de calciu, anhidru) 3,2 mg, Seleniu (selenit de sodiu) 0.15 mg, Biotin&amp;#259; 700 &amp;#956;g. (UI=Unit&amp;#259;&amp;#539;i Interna&amp;#539;ionale)   Aditivi tehnologici:  conservan&amp;#539;i, antioxidan&amp;#539;i. Aditivi senzoriali: arome.      Instruc&amp;#539;iuni privind administrarea:  Hrana se va administra &amp;#238;n stare uscat&amp;#259;, ori amestecat&amp;#259; cu ap&amp;#259; sau sup&amp;#259;. &amp;#206;ntotdeauna se va asigura o cantitate suficient&amp;#259; de ap&amp;#259; proasp&amp;#259;t&amp;#259; de b&amp;#259;ut, la dispozi&amp;#539;ia pisicii.   Recomand&amp;#259;rile de hr&amp;#259;nire con&amp;#539;inute &amp;#238;n tabelul de dozaj sunt doar cu titlu informativ.   Por&amp;#539;ia zilnic&amp;#259; depinde de starea de s&amp;#259;n&amp;#259;tate, v&amp;#226;rst&amp;#259; &amp;#537;i condi&amp;#539;ia fizic&amp;#259; a animalului, precum &amp;#537;i de anotimp.   La modificarea dietei animalului, hrana nou&amp;#259; se va introduce treptat: ini&amp;#539;ial se va amesteca produsul cu hrana administrat&amp;#259; &amp;#238;n mod curent, urm&amp;#226;nd ca peste 5-6 zile hrana nou&amp;#259; s&amp;#259; o &amp;#238;nlocuiasc&amp;#259; complet pe cea precedent&amp;#259;.   A se utiliza numai in scop furajer! A se p&amp;#259;stra la loc uscat &amp;#537;i r&amp;#259;coros ferit de razele soarelui.",
	  "sku": "ZAZA-3",
	  "mpn": "ZAZA-3",
	  "brand": {
		"@type": "Brand",
		"name": "Zaza",
		"url": "https://www.petmax.ro/produse/zaza"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "7.35",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/hrana-uscata-completa-pentru-pisici-adulte-zaza-peste-1-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Sensible 33, 2 KG",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canin-Sensible.jpg-314-7657.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-2-kg.html",
	  "description": "Royal Canin Sensible 33, 2 kg    Royal Canin Feline Sensible 33  este o hran&amp;#259; complet&amp;#259; special adaptat&amp;#259; pentru pisici adulte cu v&amp;#226;rsta peste 12 luni, ce prezint&amp;#259; sensibilitate digestiv&amp;#259;.   DIGESTIE OPTIM&amp;#258;   Unele pisici sufer&amp;#259; de sensibilitate digestiv&amp;#259;, ceea ce poate cauza apari&amp;#539;ia scaunelor moi. SENSIBLE&amp;#179;&amp;#179; con&amp;#539;ine o combina&amp;#539;ie exclusiv&amp;#259; de nutrimente ce favorizeaz&amp;#259; procesul optim de digestie (L.I.P.*), &amp;#537;i prebiotice ce men&amp;#539;in echilibrul florei intestinale. *L.I.P. : protein&amp;#259; selec&amp;#539;ionat&amp;#259; datorit&amp;#259; gradului s&amp;#259;u ridicat de asimilare.   PALATABILITATE SPORIT&amp;#258;   Cele 3 tipuri de crochete cu forme diferite, al&amp;#259;turi de aromele atent selec&amp;#539;ionale, stimuleaz&amp;#259; apetitul pisicilor ce sufer&amp;#259; de sensibilitate digestiv&amp;#259;.   APORT ENERGETIC RIDICAT   O densitate energetic&amp;#259; mai mare a hranei conduce la mese ce sunt mai reduse cantitativ &amp;#537;i astfel la o sarcin&amp;#259; mai u&amp;#537;oar&amp;#259; a aparatului digestiv. Acest aspect este foarte important &amp;#238;n cazul pisicilor ce sufer&amp;#259; de sensibilitate digestiv&amp;#259;.   S&amp;#258;N&amp;#258;TATEA APARATULUI URINAR   Re&amp;#539;et&amp;#259; special&amp;#259; ce sus&amp;#539;ine s&amp;#259;n&amp;#259;tatea aparatului urinar.      Compozitie: Orez, proteina de pasare deshidratata, grasimi animale, porumb, gluten de porumb, izolat de proteine vegetale*, proteina de porc deshidratata*, proteine de origine animala hidrolizate, drojdii, pulpa de sfecla, minerale, ulei de soia, ulei de peste, fibre vegetale, Fructo&amp;#8211;Oligo&amp;#8211;Zaharide.   *L.I.P.: Proteina selectionata pentru gradul sau ridicat de asimilare.      Aditivi nutritionali (per kg):  Vitamina A: 18200 UI, Vitamina D3: 900 UI, E1 (Fier): 39 mg, E2 (Iod): 3 mg, E4 (Cupru): 6 mg, E5 (Mangan): 50 mg, E6 (Zinc): 165 mg, E8 (Seleniu): 0,1 mg , Conservanti, Antioxidanti.      Constituenti analitici:  Proteina: 33%, Grasime: 22%, Cenusa: 6.9%, Celuloza bruta: 1.6%.   Ghid de hranire:       Greutatea pisicii               Subponderala   30 g   65 g   80 g   95 g   Greutate optima   25 g   50 g   65 g   75 g   Supraponderala   -   40 g   50 g   60 g",
	  "sku": "ROY-2",
	  "mpn": "ROY-2",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "107.87",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-2-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Sensible 33, 10 KG",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canin-Sensible.jpg-314-7657.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-10-kg.html",
	  "description": "Royal Canin Sensible 33, 10 kg    Royal Canin Feline Sensible 33  este o hran&amp;#259; complet&amp;#259; special adaptat&amp;#259; pentru pisici adulte cu v&amp;#226;rsta peste 12 luni, ce prezint&amp;#259; sensibilitate digestiv&amp;#259;.   DIGESTIE OPTIM&amp;#258;   Unele pisici sufer&amp;#259; de sensibilitate digestiv&amp;#259;, ceea ce poate cauza apari&amp;#539;ia scaunelor moi. SENSIBLE&amp;#179;&amp;#179; con&amp;#539;ine o combina&amp;#539;ie exclusiv&amp;#259; de nutrimente ce favorizeaz&amp;#259; procesul optim de digestie (L.I.P.*), &amp;#537;i prebiotice ce men&amp;#539;in echilibrul florei intestinale. *L.I.P. : protein&amp;#259; selec&amp;#539;ionat&amp;#259; datorit&amp;#259; gradului s&amp;#259;u ridicat de asimilare.   PALATABILITATE SPORIT&amp;#258;   Cele 3 tipuri de crochete cu forme diferite, al&amp;#259;turi de aromele atent selec&amp;#539;ionale, stimuleaz&amp;#259; apetitul pisicilor ce sufer&amp;#259; de sensibilitate digestiv&amp;#259;.   APORT ENERGETIC RIDICAT   O densitate energetic&amp;#259; mai mare a hranei conduce la mese ce sunt mai reduse cantitativ &amp;#537;i astfel la o sarcin&amp;#259; mai u&amp;#537;oar&amp;#259; a aparatului digestiv. Acest aspect este foarte important &amp;#238;n cazul pisicilor ce sufer&amp;#259; de sensibilitate digestiv&amp;#259;.   S&amp;#258;N&amp;#258;TATEA APARATULUI URINAR   Re&amp;#539;et&amp;#259; special&amp;#259; ce sus&amp;#539;ine s&amp;#259;n&amp;#259;tatea aparatului urinar.      Compozitie: Orez, proteina de pasare deshidratata, grasimi animale, porumb, gluten de porumb, izolat de proteine vegetale*, proteina de porc deshidratata*, proteine de origine animala hidrolizate, drojdii, pulpa de sfecla, minerale, ulei de soia, ulei de peste, fibre vegetale, Fructo&amp;#8211;Oligo&amp;#8211;Zaharide.   *L.I.P.: Proteina selectionata pentru gradul sau ridicat de asimilare.      Aditivi nutritionali (per kg):  Vitamina A: 18200 UI, Vitamina D3: 900 UI, E1 (Fier): 39 mg, E2 (Iod): 3 mg, E4 (Cupru): 6 mg, E5 (Mangan): 50 mg, E6 (Zinc): 165 mg, E8 (Seleniu): 0,1 mg , Conservanti, Antioxidanti.      Constituenti analitici:  Proteina: 33%, Grasime: 22%, Cenusa: 6.9%, Celuloza bruta: 1.6%.   Ghid de hranire:       Greutatea pisicii               Subponderala   30 g   65 g   80 g   95 g   Greutate optima   25 g   50 g   65 g   75 g   Supraponderala   -   40 g   50 g   60 g",
	  "sku": "ROY-4",
	  "mpn": "ROY-4",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  		"aggregateRating": {
			"@type": "AggregateRating",
			"ratingValue": "5",
			"reviewCount": "2",
			"bestRating": "5",
			"worstRating": "1"
		},
	   			  "review": [
	  	  	  
	  	  
	  	   {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "George Marin"
			},
		  "datePublished": "2025-08-06 10:34:39",
		  "description": "Un produs bun, la un preț corect, pe care pisicile mele îl consumă cu plăcere, iar problemele digestive pe care le aveau s-au estompat.De asemenea, livrarea produsului a fost foarte rapidă, a doua zi după ce am făcut comanda am primit coletul.",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}, {
		  "@type": "Review",
		  "author": {
				"@type" : "Person",
				"name" : "Gabriela Tugulea"
			},
		  "datePublished": "2024-07-15 12:45:49",
		  "description": "Foarte mulțumită",
		  "name": "",
		  "reviewRating": {
			"@type": "Rating",
			"bestRating": "5",
			"ratingValue": "5",
			"worstRating": "1"
		  }
		}	  ],
	  	  "offers": {
		"@type": "Offer",
		"price": "364.90",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-10-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Dental Care Adult hrana uscata pisica, reducerea formarii tartrului, 400 g",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g-492999.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g.html",
	  "description": "&amp;#183; Hran&amp;#259; echilibrat&amp;#259; &amp;#537;i complet&amp;#259; special adaptat&amp;#259; nevoilor nutri&amp;#539;ionale ale pisicilor adulte, cu v&amp;#226;rsta peste 1 an, ajut&amp;#259; la reducerea form&amp;#259;rii tartrului  &amp;#183;   Reduce formarea tartrului    &amp;#183; Tartrul reprezint&amp;#259; placa dentar&amp;#259; mineralizat&amp;#259;, iar apari&amp;#539;ia sa poate provoca apari&amp;#539;ia respira&amp;#539;iei ur&amp;#226;t mirositiare &amp;#537;i a sensibilit&amp;#259;&amp;#539;ii la nivelul gingiei. Igiena oral&amp;#259; joac&amp;#259; un rol important &amp;#238;n starea de s&amp;#259;n&amp;#259;tate general&amp;#259; a pisicii.  Ac&amp;#539;iune dubl&amp;#259;    &amp;#183; Oral Care este o formul&amp;#259; nutri&amp;#539;ional&amp;#259; echilibrat&amp;#259; cu precizie, ce ajut&amp;#259; la &amp;#238;ncetinirea ritmului de formare a tartrului &amp;#537;i men&amp;#539;ine s&amp;#259;n&amp;#259;tatea oro-dentar&amp;#259;. Ac&amp;#539;iune dubl&amp;#259;: Ac&amp;#539;iunea mecanic&amp;#259;: dimensiunea, forma &amp;#351;i textura unice ale crochetei Oral care au fost alese special, deoarece &amp;#238;ncurajeaz&amp;#259; mastica&amp;#539;ia &amp;#537;i au un efect de periaj la nivelul din&amp;#539;ilor, care &amp;#238;mpiedic&amp;#259; formarea pl&amp;#259;cii dentare. Ac&amp;#539;iunea chimic&amp;#259;: re&amp;#539;eta &amp;#238;mbog&amp;#259;&amp;#539;it&amp;#259; cu un Agent Activ (chelatori de calciu), stabilizeaz&amp;#259; calciul prezent &amp;#238;n saliv&amp;#259; &amp;#351;i previne depunerea acestuia pe din&amp;#355;i sub form&amp;#259; de tartru.  Rezultate dovedite    &amp;#183; Reducerea cu 59% a procesului de formare a tartrului dup&amp;#259; 28 de zile de administrare exlcusiv&amp;#259; a produsului Oral Care. *Studiu intern Royal Canin, 2005 - Comparat&amp;#259; cu o hran&amp;#259; de &amp;#238;ntre&amp;#539;inere care nu con&amp;#355;ine agen&amp;#355;ii activi prezen&amp;#539;i &amp;#238;n compozi&amp;#539;ia Oral Care &amp;#537;i m&amp;#259;surat&amp;#259; &amp;#238;n cazul din&amp;#539;ilor predispu&amp;#537;i la acumularea pl&amp;#259;cii.  Aparat urinar s&amp;#259;n&amp;#259;tos    &amp;#183; Re&amp;#539;eta con&amp;#539;ine un aport echilibrat de minerale, pentru a proteja s&amp;#259;n&amp;#259;tatea tractului urinar.  COMPOZI&amp;#354;IE   protein&amp;#259; deshidratat&amp;#259; de pas&amp;#259;re, orez, porumb, izolat proteic vegetal*, gr&amp;#259;simi animale, f&amp;#259;in&amp;#259; de porumb, fibre vegetale, proteine animale hidrolizate, gr&amp;#226;u, gluten de porumb, minerale, pulp&amp;#259; de sfecl&amp;#259;, ulei de pe&amp;#351;te, Fructo-Oligo-Zaharide (FOS), ulei de soia, tegumente &amp;#351;i semin&amp;#355;e de Psyllium.  ADITIVI (per kg): Aditivi nutri&amp;#355;ionali:  Vitamina A: 24500UI, Vitamina D3: 700UI, E1 (Fier): 36mg, E2 (Iod): 3,6mg, E4 (Cupru): 11mg, E5 (Mangan): 47mg, E6 (Zinc): 99mg, E8 (Seleniu): 0,06mg- Conservan&amp;#355;i- Antioxidan&amp;#355;i.  CONSTITUEN&amp;#354;I ANALITICI:  Proteine: 30%- Gr&amp;#259;simi: 15%- Cenu&amp;#351;&amp;#259;: 7%- Celuloz&amp;#259; brut&amp;#259;: 5,2%- Trifosfat pentasodic: 2g/kg.  *L.I.P.: protein&amp;#259; selec&amp;#355;ionat&amp;#259; datorit&amp;#259; gradului s&amp;#259;u ridicat de asimilare.  Ghid de hranire:      GREUTATEA PISICII   3 kg   4 kg   5 kg   6 kg   NORMOPONDERAL&amp;#258;   46 g   56 g   66 g   75 g   SUPRAPONDERAL&amp;#258;   36 g   45 g   52 g   60 g",
	  "sku": "ROY-355",
	  "mpn": "ROY-355",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "30.28",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Sterilised 7+ hrana uscata pisica sterilizata, 1.5 kg",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg-735686.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg.html",
	  "description": "&amp;#183; Hran&amp;#259; echilibrat&amp;#259; &amp;#537;i complet&amp;#259; special adaptat&amp;#259; nevoilor nutri&amp;#539;ionale ale pisicilor adulte sterlizate, cu v&amp;#226;rsta peste 7 ani  &amp;#183;   Suport pentru vitalitate    &amp;#183; Pentru a ajuta pisica &amp;#238;n fa&amp;#355;a primelor semne de &amp;#238;mb&amp;#259;tr&amp;#226;nire, re&amp;#539;eta este &amp;#238;mbog&amp;#259;&amp;#539;it&amp;#259; cu nutrimente specifice, inclusiv polifenoli din ceai verde, Vitamina C, EPA &amp; DHA.  Managementul greut&amp;#259;&amp;#539;ii    &amp;#183; Datorit&amp;#259; con&amp;#355;inutului moderat de calorii &amp;#351;i a por&amp;#539;iei zilnice de hran&amp;#259; recomandat&amp;#259;, ajut&amp;#259; la men&amp;#355;inerea greut&amp;#259;&amp;#355;ii ideale.  Func&amp;#539;ie renal&amp;#259; s&amp;#259;n&amp;#259;toas&amp;#259;    &amp;#183; Contribuie la men&amp;#355;inerea s&amp;#259;n&amp;#259;t&amp;#259;&amp;#355;ii func&amp;#539;iei renale prin con&amp;#539;inutul adaptat de fosfor.  Aparat urinar s&amp;#259;n&amp;#259;tos    &amp;#183; Re&amp;#539;et&amp;#259; special&amp;#259; ce sus&amp;#539;ine s&amp;#259;n&amp;#259;tatea aparatului urinar.  COMPOZI&amp;#354;IE   porumb, izolat de proteine vegetale*, protein&amp;#259; deshidratat&amp;#259; de pas&amp;#259;re, gluten de porumb, fibre vegetale, gr&amp;#259;simi animale, proteine animale hidrolizate, gr&amp;#226;u, orez, drojdii, minerale, pulp&amp;#259; de sfecl&amp;#259;, ulei de pe&amp;#351;te, Fructo-Oligo-Zaharide (FOS), tegumente &amp;#351;i semin&amp;#355;e de Psyllium, ulei de soia, crustacee hidrolizate (surs&amp;#259; de glucozamin&amp;#259;), extract de g&amp;#259;lbenele (surs&amp;#259; de lutein&amp;#259;), cartilaj hidrolizat (surs&amp;#259; de condroitin&amp;#259;).  ADITIVI (per kg): Aditivi nutri&amp;#355;ionali:  Vitamina A: 17000 UI, Vitamina D3: 900 UI, Vitamina C: 180 mg, E1 (Fier): 35 mg, E2 (Iod): 3,5 mg, E4 (Cupru): 11 mg, E5 (Mangan): 45 mg, E6 (Zinc): 136 mg, E8 (Seleniu): 0,06 mg - Aditivi tehnologici: Clinoptilolit de origine sedimentar&amp;#259;: 10 g - Aditivi senzoriali: Extract de ceai (surs&amp;#259; de polifenoli): 0,6 g - Conservan&amp;#355;i - Antioxidan&amp;#355;i.  CONSTITUEN&amp;#354;I ANALITICI:  Proteine: 36% - Gr&amp;#259;simi: 12% - Cenu&amp;#351;&amp;#259;: 7,6% - Celuloz&amp;#259; brut&amp;#259;: 5,3% - Fosfor: 0,73% - EPA/DHA: 3,1 g/kg.  *L.I.P.: protein&amp;#259; selec&amp;#355;ionat&amp;#259; datorit&amp;#259; gradului s&amp;#259;u ridicat de asimilare.  Ghid de hranire:      GREUTATEA PISICII   3 kg   4 kg   5 kg   6 kg   NORMOPONDERAL&amp;#258;               HR&amp;#258;NIRE EXCLUSIV CU CROCHETE   48 g   59 g   70 g   79 g   HR&amp;#258;NIRE MIXT&amp;#258; (HRAN&amp;#258; UMED&amp;#258; + CROCHETE)   1 plic Sterilised + 31 g crochete   1 plic Sterilised + 42 g crochete   1 plic Sterilised + 52 g crochete   1 plic Sterilised + 62 g crochete                  SUPRAPONDERAL&amp;#258;               HR&amp;#258;NIRE EXCLUSIV CU CROCHETE   39 g   47 g   56 g   63 g   HR&amp;#258;NIRE MIXT&amp;#258; (HRAN&amp;#258; UMED&amp;#258; + CROCHETE)   1 plic Sterilised + 21 g crochete   1 plic Sterilised + 30 g crochete   1 plic Sterilised + 38 g crochete   1 plic Sterilised + 46 g crochete",
	  "sku": "ROY-366",
	  "mpn": "ROY-366",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "88.94",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	},	
		
	{
	  "@context": "https://schema.org/",
	  "@type": "Product",
	  "name": "Royal Canin Appetite Control Care, hrana umeda pisici, adult sterilizat, reglarea apetitului, (in sos), 1 x85g",
	  "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g-783667.jpg",
	  "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g.html",
	  "description": "Caracteristici/beneficii principale:   &amp;middot; Rezultate dovedite  &amp;middot; Reglarea apetitului: crează senzaţia de saţietate  &amp;middot; Managementul greutăţii: ajută la reducerea riscului de creştere excesivă &amp;icirc;n greutate  ROYAL CANIN&amp;reg; Appetite Control Care  hrană umedă sub formă de bucăţele de carne &amp;icirc;n sos este creată special pentru pisicile adulte sterilizate, cu rolul de a reduce comportamentul de cerșit &amp;icirc;ntre mese și a limita creșterea excesivă &amp;icirc;n greutate.  ROYAL CANIN&amp;reg; Appetite Control Care  hrană umedă sub formă de bucăţele de carne &amp;icirc;n sos are un conţinut specific de umiditate, pentru a satisface apetitul pisicilor ce au tendinţa de a cerşi hrană &amp;icirc;ntre mese.  ROYAL CANIN&amp;reg; Appetite Control Care  hrană umedă sub formă de bucăţele de carne &amp;icirc;n sos este formulată cu un aport moderat de grăsimi şi un conţinut precis de energie, ce contribuie la menţinerea pisicii la o greutate sănătoasă şi &amp;icirc;n formă optimă.  &amp;Icirc;n cadrul studiului efectuat la nivel intern, mai mult de 90% dintre proprietarii de pisicii participanţi au raportat o reducere a comportamentului de cerşit, după doar 4 săptăm&amp;acirc;ni de administrare a acestui produs.  Pentru a răspunde preferinței fiecărei pisici, hrana umedă  ROYAL CANIN&amp;reg; Appetite Control Care  este disponibilă şi sub formă de hrană uscată, cu crochete crocante apetisante. &amp;Icirc;n cazul &amp;icirc;n care pisicii dumneavoastră &amp;icirc;i place un mix de hrană umedă și uscată, asigurați-vă că verificați recomandările privind hrănirea mixtă, prezente pe ambalaj, pentru a-i oferi cantitatea optimă din fiecare sortiment.  COMPOZIȚIE   Carne și produse derivate de origine animală, cereale, derivate de origine vegetală, extracte proteice vegetale, minerale.  ADITIVI (PER KG)  Aditivi nutriţionali:  Vitamina D3: 130 UI, Fier (3b103): 3 mg, Iod (3b202): 0.29 mg, Copper (3b405, 3b406): 2.3 mg, Mangan (3b502, 3b503, 3b504): 0.9 mg, Zinc (3b603, 3b605, 3b606): 9 mg.  TABEL DE HRANIRE      GREUTATEA PISICII   HRANIRE EXCLUSIVA HRANA UMEDA   HRANIRE MIXTA CU CROCHETE   4KG   3 + 1/2   1 plic + 43g crochete",
	  "sku": "ROY-379",
	  "mpn": "ROY-379",
	  "brand": {
		"@type": "Brand",
		"name": "Royal Canin",
		"url": "https://www.petmax.ro/produse/royal-canin"
	  },

	  			  "offers": {
		"@type": "Offer",
		"price": "7.15",
		"availability": "https://schema.org/InStock",
		"priceValidUntil": "2025-10-12",
		"priceCurrency": "RON",
		"itemCondition": "https://schema.org/NewCondition",
		"url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g.html",
		"seller": {
		  "@type": "Organization",
		  "name": "Zuzi Vet Farmaxia SRL 1"
		}	  }
	}	
		]
	</script>

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "BreadcrumbList",
 "itemListElement":
 [
						{
				
				"@type": "ListItem",
				"position": 1,
				"item":
						{
						"@id": "https://www.petmax.ro/hrana-accesorii-pisici",
						"name": "Pisici"
						}
				},
							  {
   "@type": "ListItem",
  "position": 2,
  "item":
   {
     "@id": "https://www.petmax.ro/hrana-uscata-pisici",
     "name": "Hrana Uscata Pisici"
   }
  }
  
 ]
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "itemListElement": [
      {
      "@type":"ListItem",
      "name": "Servetele umede Antibacterial Pet WET Wipes, BABY POWDER- pachet 80 buc",
      "position":1,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/servetele-umede-absorbant-plus-antibacterian-pet-wipes-aloe-vera-80-bucati-copie-1787-8871.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/servetele-umede-antibacterial-pet-wet-wipes-baby-powder-pachet-80-buc.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Feline Sterilised 37, 2 kg",
      "position":2,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canine-Feline-Sterilised-37,-2-kg.jpg-252-2856.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-2-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Kitten, 400 g",
      "position":3,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-kitten-400-g-198613.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-kitten-400-g.html"
    },      {
      "@type":"ListItem",
      "name": "Cat Chow Adult Ton si Somon 15 kg",
      "position":4,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/cat-chow-adult-ton-si-somon-15-kg-57-4124.png",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/cat-chow-adult-ton-si-somon-15-kg.html"
    },      {
      "@type":"ListItem",
      "name": "4T Veterinary Diet Intestinal Cat VetExpert, 2 kg",
      "position":5,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-gastro-intestinal-cat-400-g-copie-1202-8069.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/4t-veterinary-diet-intestinal-cat-vetexpert-2-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Brit Care Cat Fillets in Gravy Choise Chicken 85 g",
      "position":6,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/brit-care-cat-fillets-in-gravy-with-hearty-duck-85-g-copie-989460.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-choise-chicken-85-g.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Feline Sterilised 37, 400 g",
      "position":7,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canine-Feline-Sterilised-37,--400-g.jpg-251-3621.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-sterilised-37-400-g.html"
    },      {
      "@type":"ListItem",
      "name": "ROYAL CANIN Feline Care Nutrition Hair&amp;Skin Care, plic hrană umedă pisici, piele și blană, (în sos), 1x85g",
      "position":8,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g-399881.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g.html"
    },      {
      "@type":"ListItem",
      "name": "Purina Cat Chow Pisica Adult cu Pui - 15 kg",
      "position":9,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/purina-cat-chow-pisica-adult-cu-pui-15-kg-55-2811.png",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/purina-cat-chow-pisica-adult-cu-pui-15-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Feline Digestive Care, 10 kg",
      "position":10,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-feline-digestive-care-10-kg-065339.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-feline-digestive-care-10-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Hair &amp; Skin Care, 2 kg",
      "position":11,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-hair-skin-care-2-kg-351071.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-hair-skin-care-2-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Brit Care Cat Fillets in Gravy With Savory Salmon 85 g",
      "position":12,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/brit-care-cat-fillets-in-gravy-choise-chicken-85-g-copie-169643.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/brit-care-cat-fillets-in-gravy-with-savory-salmon-85-g.html"
    },      {
      "@type":"ListItem",
      "name": "Parakill 5 ml (100 picaturi)",
      "position":13,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/parakill-5-ml-100-picaturi-323-500x500.jpg-92-6694.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/parakill-5-ml-100-picaturi.html"
    },      {
      "@type":"ListItem",
      "name": "Equilibrio Cats Adult pisici castrate, 7.5 kg",
      "position":14,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/taste-of-the-wild-lowland-creek-feline-6-6-kg-copie-1697-3701.png",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/equilibrio-cats-adult-pisici-castrate-7-5-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin British Shorthair Adult hrana umeda pisica (in sos), 1 x 85 g",
      "position":15,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g-774082.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Urinary Care, 10 kg",
      "position":16,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-urinary-care-10-kg-745160.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-urinary-care-10-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Exigent Savour, 2 kg",
      "position":17,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-exigent-savour-400-g-copie-1483-3971.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-exigent-savour-2-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Cherie Adult Urinary Cat Pui in Sos de Dovleac 80 g",
      "position":18,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/cherie-adult-urinary-cat-ton-cu-morcovi-in-sos-copie-176413.png",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/cherie-adult-urinary-cat-pui-in-sos-de-dovleac.html"
    },      {
      "@type":"ListItem",
      "name": "Hrana Uscata Completa pentru Pisici adulte, Zaza, Peste, 1 kg",
      "position":19,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/hrana-uscata-completa-pentru-pisici-adulte-zaza-vita-1-kg-copie-106083.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/hrana-uscata-completa-pentru-pisici-adulte-zaza-peste-1-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Sensible 33, 2 KG",
      "position":20,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canin-Sensible.jpg-314-7657.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-2-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Sensible 33, 10 KG",
      "position":21,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/Royal-Canin-Sensible.jpg-314-7657.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sensible-33-10-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Dental Care Adult hrana uscata pisica, reducerea formarii tartrului, 400 g",
      "position":22,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g-492999.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Sterilised 7+ hrana uscata pisica sterilizata, 1.5 kg",
      "position":23,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg-735686.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg.html"
    },      {
      "@type":"ListItem",
      "name": "Royal Canin Appetite Control Care, hrana umeda pisici, adult sterilizat, reglarea apetitului, (in sos), 1 x85g",
      "position":24,
      "image": "https://gomagcdn.ro/domains/petmax.ro/files/product/medium/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g-783667.jpg",
      "url": "https://www.petmax.ro/hrana-uscata-pisici/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g.html"
    }    ]
}
</script><script>
$($GomagConfig.phoneSectionSelector).addClass('hide');
$($GomagConfig.defaultDefaultInformationRequest).addClass('hide');
$('#qck-order-btn').addClass('hide');
$('.gomag_footer_end').addClass('hide');
$('.phone-m').addClass('hide');
$('.contact-phone').addClass('hide');
$('.-g-whatsapp').addClass('hide');
$('.-g-facebook-send-message').addClass('hide');
</script>
<script src="https://event.2performant.com/javascripts/postmessage.js"></script>
<script>
window.dp_network_url = 'event.2performant.com';
window.dp_campaign_unique = '07e65acfe';
window.dp_cookie_result = function(data){
if(data && data.indexOf(":click:")) {
jQuery($GomagConfig.phoneSectionSelector).addClass('hide');
jQuery($GomagConfig.defaultDefaultInformationRequest).addClass('hide');
jQuery('.gomag_footer_end').addClass('hide');
jQuery('.phone-m').addClass('hide');
jQuery('.contact-phone').addClass('hide');
jQuery('.-g-facebook-send-message').addClass('hide');
jQuery('.-g-whatsapp').addClass('hide');
$('#qck-order-btn').addClass('hide');
$.Gomag.trigger('User/Data/AffiliateMarketing/HideTrafiLeak');
} else {
jQuery($GomagConfig.phoneSectionSelector).removeClass('hide');
jQuery($GomagConfig.defaultDefaultInformationRequest).removeClass('hide');
jQuery('.gomag_footer_end').removeClass('hide');
jQuery('.phone-m').removeClass('hide');
jQuery('.contact-phone').removeClass('hide');
jQuery('.-g-whatsapp').removeClass('hide');
jQuery('.-g-facebook-send-message').removeClass('hide');
$('#qck-order-btn').removeClass('hide');
}
}
xtd_receive_cookie();
</script><iframe id="xtd_receiver_0.4290111061909163" height="1" width="1" scrolling="no" marginheight="0" marginwidth="0" frameborder="0" src="https://event.2performant.com/events/cookie_get?campaign_unique=07e65acfe#https%3A%2F%2Fwww.petmax.ro%2Fhrana-uscata-pisici"></iframe>
<style>
iframe[id^="xtd_receiver_"]{ display: none !important;}
</style><!-- Facebook Pixel Code -->

				<noscript><img height="1" width="1" alt="facebook" title="facebook" style="display:none"
				src="https://www.facebook.com/tr?id=299141791235044&ev=PageView&noscript=1"
				/></noscript>
				<!-- End Facebook Pixel Code --><!--Start of Tawk.to Script-->
<script type="text/javascript">
var Tawk_API=Tawk_API||{}, Tawk_LoadStart=new Date();
(function(){
var s1=document.createElement("script"),s0=document.getElementsByTagName("script")[0];
s1.async=true;
s1.src='https://embed.tawk.to/5ded169543be710e1d211c9a/default';
s1.charset='UTF-8';
s1.setAttribute('crossorigin','*');
s0.parentNode.insertBefore(s1,s0);
})();
</script>
<!--End of Tawk.to Script--> <!-- Newsman Remarketing -->
<script type="text/javascript">
var _nzm = _nzm || [];
var _nzm_config = _nzm_config || [];
(function() {
    if (!_nzm.track) {
        var a, methods, i;
        a = function(f) {
            return function() {
                _nzm.push([f].concat(Array.prototype.slice.call(arguments, 0)));
            }
        };
        methods = ["identify", "track", "run"];
        for(i = 0; i < methods.length; i++) {
            _nzm[methods[i]] = a(methods[i])
        };
        s = document.getElementsByTagName("script")[0];
        var script_dom = document.createElement("script");
        script_dom.async = true;
        script_dom.id    = "nzm-tracker";
        script_dom.setAttribute("data-site-id", "92018-5283-000000000000000000000000-2b42ec84bdc085317fb6cd9e9e578ca9");
        script_dom.src = "https://retargeting.newsmanapp.com/js/retargeting/track.js";
        s.parentNode.insertBefore(script_dom, s);
	}
})();
</script>
<!-- End Newsman Remarketing -->					
		<script>
			function showInfoCompare(){
				$('.setCompareInfoH').addClass('visible');
				setTimeout(function(){
					$('.setCompareInfoH').removeClass('visible');
					$('.closeList-pp').click();
				},5000);
			}
			$(document).ready(function(){
				/*$('.compareProductClse').click(function(){
					$('.setCompareInfoH').removeClass('visible');
				});*/

				if($('.add2cart-pp').length > 1){
					$('.catListPP').remove();
				};
			})
		</script>
		<script>
			$(document).on('click', '.qtyplus', function(e){

				$.Gomag.increaseQuantity($(this).data('id'));
				if($.Gomag.isMaxQuantity($(this).data('id'))){
					$(this).css('opacity', '0.5');
				}else {
					$(this).css('opacity', '1');
				}

				if($.Gomag.isMinQuantity($(this).data('id'))){
					$(this).siblings('.qtyminus').css('opacity', '0.5');
				}else {
					$(this).siblings('.qtyminus').css('opacity', '1');
				}
				e.stopImmediatePropagation();
			});

			$(document).on('click', '.qtyminus', function(e) {

				$.Gomag.decreaseQuantity($(this).data('id'));
				if($.Gomag.isMinQuantity($(this).data('id'))){
					$(this).css('opacity', '0.5');
				}else {
					$(this).css('opacity', '1');
				}

				if($.Gomag.isMaxQuantity($(this).data('id'))){
					$(this).siblings('.qtyplus').css('opacity', '0.5');
				}else {
					$(this).siblings('.qtyplus').css('opacity', '1');
				}
				e.stopImmediatePropagation();
			});
		</script>

		
		<script>
			$.Gomag.bind('User/Ajax/Data/Loaded', function(event, data){
				let cartSubtotal = 0;

				if (data && data.data && data.data.cart &&
					data.data.cart.subtotal !== undefined && data.data.cart.subtotal !== null) {

					const parsedSubtotal = parseFloat(data.data.cart.subtotal);
					if (!isNaN(parsedSubtotal)) {
						cartSubtotal = parsedSubtotal;
					}
				}

				if (cartSubtotal <= 0 && $.Gomag && $.Gomag.envData &&
					$.Gomag.envData.cartSubtotal !== undefined && $.Gomag.envData.cartSubtotal !== null) {

					const envSubtotal = parseFloat($.Gomag.envData.cartSubtotal);
					if (!isNaN(envSubtotal) && envSubtotal > 0) { 
						cartSubtotal = envSubtotal;
					}
				}

				$.Gomag.loadWidgets(true, cartSubtotal);
			});
			$.Gomag.bind('Product/Add/To/Cart/After', function addToCartPopup(response, data){
				let cartData = {};
				let cartSubtotal = 0;

				if (data && data.data) {
					try {
						cartData = jQuery.parseJSON(data.data);
					} catch (e) {
						cartData = {};
					}
				}

				if (cartData.subtotal !== undefined && cartData.subtotal !== null) {
					const parsedSubtotal = parseFloat(cartData.subtotal);
					if (!isNaN(parsedSubtotal)) {
						cartSubtotal = parsedSubtotal;
					}
				}

				if (cartSubtotal <= 0 && $.Gomag && $.Gomag.envData && $.Gomag.envData.cartSubtotal !== undefined && $.Gomag.envData.cartSubtotal !== null) {
					const envSubtotal = parseFloat($.Gomag.envData.cartSubtotal);
					if (!isNaN(envSubtotal) && envSubtotal > 0) {
						cartSubtotal = envSubtotal;
					}
				}

				$.Gomag.loadWidgets(true, cartSubtotal);
				$.Gomag.displayAddToCartPopup(response, data);
			});

			$.Gomag.bind('Product/Add/To/Wishlist/After', function addToCartPopup(response, data){
					if(data.data.action == undefined || data.data.action == 'add')
					{
						$('.pop-r-txt-add').removeClass('hide');
						$('.pop-r-txt-delete').addClass('hide');
						$('.wishlistPopupIcon').addClass('icon-selected');
					}
					else if(data.data.action == 'remove')
					{
						$('.pop-r-txt-add').addClass('hide');
						$('.pop-r-txt-delete').removeClass('hide');
						$('.wishlistPopupIcon').removeClass('icon-selected');
					}
					$('.wishlist-pp').addClass('visible');
					setTimeout(function(){
						$('.wishlist-pp').removeClass('visible');
					},5000);

			})
		</script>

		<div class="setCompareInfoH">
			<div style="display: flex;justify-content: space-between;flex-direction: row;align-items: center;">
				<div style="overflow:hidden;padding-right: 12px;width:100%;">
					<p class="prod-det-ttl" id="wishlistProducts">Compara produse</p>
					<p class="pop-r-txt">Trebuie sa mai adaugi cel putin un produs pentru a compara produse.</p>
				</div>
				<i class="fa fa-times close-pp" aria-hidden="true"></i>
			</div>
		</div> <!-- end compare popup -->

		<div class="wishlist-pp">
			<div style="display: flex;justify-content: space-between;flex-direction: row;align-items: center;">
				<i class="fa fa-heart wishlistPopupIcon" aria-hidden="true"></i>
				<div style="overflow:hidden;padding:0 12px;width:100%;">
					<p class="prod-det-ttl" id="addedProductWishlist"></p>
					<p class="pop-r-txt pop-r-txt-add">A fost adaugat la favorite!</p>
					<p class="pop-r-txt pop-r-txt-delete hide">A fost sters din favorite!</p>
				</div>
				<i class="fa fa-times close-pp" aria-hidden="true"></i>
			</div>
		</div>

		
					<script>
	$(document).ready(function(){
		$.Gomag.bind('User/Data/Response', function(event, data){
			cart = data.cart;
				if(cart != undefined){
					$('.q-cart').html(cart.quantity);
					if(parseFloat(cart.quantity) > 0)
					{
						$('.q-cart').removeClass('hide');
					}
					else
					{
						$('.q-cart').addClass('hide');
					}
					$('.cartPrice').html(cart.subtotal+' '+cart.currency);
					$('.cartPrice').show();
					$('.cart .fa-angle-down').show();
					$('.cartProductCount').html(cart.itemCount);

					$(document).trigger('Gomag.ajaxContentLoaded', [data]);
				}
		});
		$.Gomag.bind('User/Data/Response', function(event, data){
				 wishlistProductCount = data.wishlistProductCount;
				 stockAlertProductsCount = data.stockAlertProductsCount;
				 estimateShippingPriceForProduct = data.estimateShippingPriceForProduct;

				 if(wishlistProductCount == undefined)
				 {
					wishlistProductCount = 0;
				 }

				 if(stockAlertProductsCount != undefined && parseInt(stockAlertProductsCount) > 0)
				 {
					wishlistProductCount = parseInt(wishlistProductCount) + parseInt(stockAlertProductsCount);
				 }

				 if(wishlistProductCount != undefined && $('.wishlist-header .-g-wishlist-product-count').length)
				 {
					$('span.-g-wishlist-product-count').html(wishlistProductCount);
					if(parseInt(wishlistProductCount) > 0)
					{
						$('.wishlist-header').removeClass('hide');
						$('.wishlist-header-m').removeClass('hide');
						$('.-g-wishlist-product-count').removeClass('-g-hide');
					}
					else
					{
						$('.-g-wishlist-product-count').addClass('-g-hide');
					}
				 }

				 if(estimateShippingPriceForProduct != undefined && estimateShippingPriceForProduct != '' && $('.__shippingPriceTemplate').length)
				 {
					$('.__shippingPriceTemplate').html(estimateShippingPriceForProduct);

				 }

			});
	})
</script>
		

		<script>

			$(document).ready(function(){
				$.Gomag.init({"env":{"Product\/Category":"6","Product\/SortType":"buys"},"CID":"b330a1275af8905e391b1059ce6e6f59","widgetUrl":"https:\/\/www.petmax.ro\/widget.js","ajaxLoadUserDataUrl":"https:\/\/www.petmax.ro\/request\/data","ajaxLoadUserProductsUrl":"https:\/\/www.petmax.ro\/request\/product?h=","cartSummaryUrl":"https:\/\/www.petmax.ro\/cart-dropdown","orderCkeckoutValidUrl":"https:\/\/www.petmax.ro\/finalizeaza-comanda?validateOnly=1","orderCkeckoutSaveUrl":"https:\/\/www.petmax.ro\/finalizeaza-comanda?ajaxSave=1","orderCheckoutUrl":"https:\/\/www.petmax.ro\/finalizeaza-comanda","orderUrl":"https:\/\/www.petmax.ro\/cos-de-cumparaturi","addToCartUrl":"https:\/\/www.petmax.ro\/cart-update","envData":{"products":{"1787":{"id":1787,"sku":"VET-92","parent":1787,"name":"Servetele umede Antibacterial Pet WET Wipes, BABY POWDER- pachet 80 buc","price":"18.38","basePrice":"28.27","currency":"Lei","brand":"VET EXPERT","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/servetele-umede-absorbant-plus-antibacterian-pet-wipes-aloe-vera-80-bucati-copie-1787-8871.jpg","hasImage":1,"stepQuantity":"1.00","realStock":674,"stock":674,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/servetele-umede-antibacterial-pet-wet-wipes-baby-powder-pachet-80-buc.html","vat":21,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"80 Bucati","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"28.2700","special_price":"27.1500","final_price":"18.38","base_price":"28.27","list_price":"0.0000","price_no_vat":"23.3600","special_price_no_vat":"22.4400","final_price_no_vat":15.19,"base_price_no_vat":23.36,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"5.5002","special_price":"5.2823","final_price":"3.58","base_price":"5.50","list_price":"0.0000","price_no_vat":"4.5449","special_price_no_vat":"4.3659","final_price_no_vat":2.96,"base_price_no_vat":4.55,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"252":{"id":252,"sku":"ROY-213","parent":252,"name":"Royal Canin Feline Sterilised 37, 2 kg","price":"84.60","basePrice":"115.89","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/Royal-Canine-Feline-Sterilised-37,-2-kg.jpg-252-2856.jpg","hasImage":1,"stepQuantity":"1.00","realStock":24,"stock":24,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-feline-sterilised-37-2-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"2 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"115.8900","special_price":"0.0000","final_price":"84.60","base_price":"115.89","list_price":"0.0000","price_no_vat":"104.4100","special_price_no_vat":"0.0000","final_price_no_vat":76.22,"base_price_no_vat":104.41,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"22.5476","special_price":"0.0000","final_price":"16.46","base_price":"22.55","list_price":"0.0000","price_no_vat":"20.3141","special_price_no_vat":"0.0000","final_price_no_vat":14.83,"base_price_no_vat":20.32,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"243":{"id":243,"sku":"ROY-223","parent":243,"name":"Royal Canin Kitten, 400 g","price":"28.32","basePrice":"30.45","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-kitten-400-g-198613.jpg","hasImage":1,"stepQuantity":"1.00","realStock":914,"stock":914,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-kitten-400-g.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"400 g","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"30.4500","special_price":"0.0000","final_price":"28.32","base_price":"30.45","list_price":"0.0000","price_no_vat":"27.4300","special_price_no_vat":"0.0000","final_price_no_vat":25.51,"base_price_no_vat":27.43,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"5.9244","special_price":"0.0000","final_price":"5.51","base_price":"5.92","list_price":"0.0000","price_no_vat":"5.3368","special_price_no_vat":"0.0000","final_price_no_vat":4.96,"base_price_no_vat":5.33,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"57":{"id":57,"sku":"PUR-14","parent":57,"name":"Cat Chow Adult Ton si Somon 15 kg","price":"202.65","basePrice":"315.69","currency":"Lei","brand":"PURINA","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/cat-chow-adult-ton-si-somon-15-kg-57-4124.png","hasImage":1,"stepQuantity":"1.00","realStock":807,"stock":807,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/cat-chow-adult-ton-si-somon-15-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"15 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"315.6900","special_price":"202.6500","final_price":"202.65","base_price":"315.69","list_price":"0.0000","price_no_vat":"284.4100","special_price_no_vat":"182.5700","final_price_no_vat":182.57,"base_price_no_vat":284.41,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"61.4208","special_price":"39.4277","final_price":"39.43","base_price":"61.42","list_price":"0.0000","price_no_vat":"55.3349","special_price_no_vat":"35.5209","final_price_no_vat":35.52,"base_price_no_vat":55.33,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"1202":{"id":1202,"sku":"VET-47","parent":1202,"name":"4T Veterinary Diet Intestinal Cat VetExpert, 2 kg","price":"77.64","basePrice":"119.45","currency":"Lei","brand":"VET EXPERT","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-gastro-intestinal-cat-400-g-copie-1202-8069.jpg","hasImage":1,"stepQuantity":"1.00","realStock":803,"stock":803,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/4t-veterinary-diet-intestinal-cat-vetexpert-2-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"2 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"119.4500","special_price":"0.0000","final_price":"77.64","base_price":"119.45","list_price":"0.0000","price_no_vat":"107.6100","special_price_no_vat":"0.0000","final_price_no_vat":69.95,"base_price_no_vat":107.61,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"23.2402","special_price":"0.0000","final_price":"15.11","base_price":"23.24","list_price":"0.0000","price_no_vat":"20.9367","special_price_no_vat":"0.0000","final_price_no_vat":13.61,"base_price_no_vat":20.94,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"3234":{"id":3234,"sku":"BRI-77","parent":3234,"name":"Brit Care Cat Fillets in Gravy Choise Chicken 85 g","price":"5.36","basePrice":"6.54","currency":"Lei","brand":"Brit","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/brit-care-cat-fillets-in-gravy-with-hearty-duck-85-g-copie-989460.jpg","hasImage":1,"stepQuantity":"1.00","realStock":919,"stock":919,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/brit-care-cat-fillets-in-gravy-choise-chicken-85-g.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"85 g","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"6.5400","special_price":"5.3600","final_price":"5.36","base_price":"6.54","list_price":"0.0000","price_no_vat":"5.8900","special_price_no_vat":"4.8300","final_price_no_vat":4.83,"base_price_no_vat":5.89,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"1.2724","special_price":"1.0428","final_price":"1.04","base_price":"1.27","list_price":"0.0000","price_no_vat":"1.1460","special_price_no_vat":"0.9397","final_price_no_vat":0.94,"base_price_no_vat":1.14,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"251":{"id":251,"sku":"ROY-212","parent":251,"name":"Royal Canin Feline Sterilised 37, 400 g","price":"24.61","basePrice":"26.46","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/Royal-Canine-Feline-Sterilised-37,--400-g.jpg-251-3621.jpg","hasImage":1,"stepQuantity":"1.00","realStock":787,"stock":787,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-feline-sterilised-37-400-g.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"400 g","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"26.4600","special_price":"0.0000","final_price":"24.61","base_price":"26.46","list_price":"0.0000","price_no_vat":"23.8400","special_price_no_vat":"0.0000","final_price_no_vat":22.17,"base_price_no_vat":23.84,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"5.1481","special_price":"0.0000","final_price":"4.79","base_price":"5.15","list_price":"0.0000","price_no_vat":"4.6383","special_price_no_vat":"0.0000","final_price_no_vat":4.32,"base_price_no_vat":4.64,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"2998":{"id":2998,"sku":"ROY-375","parent":2998,"name":"ROYAL CANIN Feline Care Nutrition Hair&amp;Skin Care, plic hran\u0103 umed\u0103 pisici, piele \u0219i blan\u0103, (\u00een sos), 1x85g","price":"7.15","basePrice":"7.69","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g-399881.jpg","hasImage":1,"stepQuantity":"1.00","realStock":566,"stock":566,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-intense-beauty-care-adult-hrana-umeda-pisica-piele-si-blana-sanatoase-in-sos-1-x-85-g.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"1 x 85 g","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"7.6900","special_price":"0.0000","final_price":"7.15","base_price":"7.69","list_price":"0.0000","price_no_vat":"6.9300","special_price_no_vat":"0.0000","final_price_no_vat":6.44,"base_price_no_vat":6.93,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"1.4962","special_price":"0.0000","final_price":"1.39","base_price":"1.50","list_price":"0.0000","price_no_vat":"1.3483","special_price_no_vat":"0.0000","final_price_no_vat":1.25,"base_price_no_vat":1.35,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"55":{"id":55,"sku":"PUR-13","parent":55,"name":"Purina Cat Chow Pisica Adult cu Pui - 15 kg","price":"203.65","basePrice":"315.69","currency":"Lei","brand":"PURINA","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/purina-cat-chow-pisica-adult-cu-pui-15-kg-55-2811.png","hasImage":1,"stepQuantity":"1.00","realStock":9707,"stock":9707,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/purina-cat-chow-pisica-adult-cu-pui-15-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"15 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"315.6900","special_price":"203.6500","final_price":"203.65","base_price":"315.69","list_price":"222.0000","price_no_vat":"284.4100","special_price_no_vat":"183.4700","final_price_no_vat":183.47,"base_price_no_vat":284.41,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"61.4208","special_price":"39.6222","final_price":"39.62","base_price":"61.42","list_price":"43.1924","price_no_vat":"55.3349","special_price_no_vat":"35.6960","final_price_no_vat":35.69,"base_price_no_vat":55.33,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"250":{"id":250,"sku":"ROY-194","parent":250,"name":"Royal Canin Feline Digestive Care, 10 kg","price":"376.44","basePrice":"482.62","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-feline-digestive-care-10-kg-065339.jpg","hasImage":1,"stepQuantity":"1.00","realStock":2,"stock":2,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-feline-digestive-care-10-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"10 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"482.6200","special_price":"0.0000","final_price":"376.44","base_price":"482.62","list_price":"0.0000","price_no_vat":"434.7900","special_price_no_vat":"0.0000","final_price_no_vat":339.14,"base_price_no_vat":434.79,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"93.8988","special_price":"0.0000","final_price":"73.24","base_price":"93.90","list_price":"0.0000","price_no_vat":"84.5930","special_price_no_vat":"0.0000","final_price_no_vat":65.98,"base_price_no_vat":84.59,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"269":{"id":269,"sku":"ROY-245","parent":269,"name":"Royal Canin Hair &amp; Skin Care, 2 kg","price":"132.68","basePrice":"142.67","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-hair-skin-care-2-kg-351071.jpg","hasImage":1,"stepQuantity":"1.00","realStock":9998,"stock":9998,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-hair-skin-care-2-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"2 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"142.6700","special_price":"0.0000","final_price":"132.68","base_price":"142.67","list_price":"97.6900","price_no_vat":"128.5300","special_price_no_vat":"0.0000","final_price_no_vat":119.53,"base_price_no_vat":128.53,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"27.7579","special_price":"0.0000","final_price":"25.81","base_price":"27.76","list_price":"19.0066","price_no_vat":"25.0069","special_price_no_vat":"0.0000","final_price_no_vat":23.25,"base_price_no_vat":25.01,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"3235":{"id":3235,"sku":"BRI-79","parent":3235,"name":"Brit Care Cat Fillets in Gravy With Savory Salmon 85 g","price":"5.36","basePrice":"6.31","currency":"Lei","brand":"Brit","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/brit-care-cat-fillets-in-gravy-choise-chicken-85-g-copie-169643.jpg","hasImage":1,"stepQuantity":"1.00","realStock":965,"stock":965,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/brit-care-cat-fillets-in-gravy-with-savory-salmon-85-g.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"85 g","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"6.3100","special_price":"5.3600","final_price":"5.36","base_price":"6.31","list_price":"0.0000","price_no_vat":"5.6800","special_price_no_vat":"4.8300","final_price_no_vat":4.83,"base_price_no_vat":5.68,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"1.2277","special_price":"1.0428","final_price":"1.04","base_price":"1.23","list_price":"0.0000","price_no_vat":"1.1051","special_price_no_vat":"0.9397","final_price_no_vat":0.94,"base_price_no_vat":1.11,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"92":{"id":92,"sku":"ROM-21","parent":92,"name":"Parakill 5 ml (100 picaturi)","price":"60.08","basePrice":"60.08","currency":"Lei","brand":"Romvac","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/parakill-5-ml-100-picaturi-323-500x500.jpg-92-6694.jpg","hasImage":1,"stepQuantity":"1.00","realStock":7613,"stock":7613,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/parakill-5-ml-100-picaturi.html","vat":21,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"5 ml","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"60.0800","special_price":"0.0000","final_price":"60.08","base_price":"60.08","list_price":"0.0000","price_no_vat":"49.6500","special_price_no_vat":"0.0000","final_price_no_vat":49.65,"base_price_no_vat":49.65,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"11.6892","special_price":"0.0000","final_price":"11.69","base_price":"11.69","list_price":"0.0000","price_no_vat":"9.6599","special_price_no_vat":"0.0000","final_price_no_vat":9.66,"base_price_no_vat":9.66,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"1697":{"id":1697,"sku":"EQU-4","parent":1697,"name":"Equilibrio Cats Adult pisici castrate, 7.5 kg","price":"191.90","basePrice":"206.35","currency":"Lei","brand":"Equilibrio","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/taste-of-the-wild-lowland-creek-feline-6-6-kg-copie-1697-3701.png","hasImage":1,"stepQuantity":"1.00","realStock":902,"stock":902,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/equilibrio-cats-adult-pisici-castrate-7-5-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"7.5 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"206.3500","special_price":"191.9000","final_price":"191.90","base_price":"206.35","list_price":"0.0000","price_no_vat":"185.9000","special_price_no_vat":"172.8800","final_price_no_vat":172.88,"base_price_no_vat":185.9,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"40.1476","special_price":"37.3362","final_price":"37.34","base_price":"40.15","list_price":"0.0000","price_no_vat":"36.1688","special_price_no_vat":"33.6356","final_price_no_vat":33.64,"base_price_no_vat":36.17,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"2991":{"id":2991,"sku":"ROY-369","parent":2991,"name":"Royal Canin British Shorthair Adult hrana umeda pisica (in sos), 1 x 85 g","price":"5.51","basePrice":"7.06","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g-774082.jpg","hasImage":1,"stepQuantity":"1.00","realStock":920,"stock":920,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-british-shorthair-adult-hrana-umeda-pisica-in-sos-1-x-85-g.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"1 x 85 g","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"7.0600","special_price":"0.0000","final_price":"5.51","base_price":"7.06","list_price":"0.0000","price_no_vat":"6.3600","special_price_no_vat":"0.0000","final_price_no_vat":4.96,"base_price_no_vat":6.36,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"1.3736","special_price":"0.0000","final_price":"1.07","base_price":"1.37","list_price":"0.0000","price_no_vat":"1.2374","special_price_no_vat":"0.0000","final_price_no_vat":0.96,"base_price_no_vat":1.23,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"1505":{"id":1505,"sku":"ROY-229","parent":1505,"name":"Royal Canin Urinary Care, 10 kg","price":"376.44","basePrice":"482.62","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-urinary-care-10-kg-745160.jpg","hasImage":1,"stepQuantity":"1.00","realStock":8,"stock":8,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-urinary-care-10-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"10 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"482.6200","special_price":"0.0000","final_price":"376.44","base_price":"482.62","list_price":"0.0000","price_no_vat":"434.7900","special_price_no_vat":"0.0000","final_price_no_vat":339.14,"base_price_no_vat":434.79,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"93.8988","special_price":"0.0000","final_price":"73.24","base_price":"93.90","list_price":"0.0000","price_no_vat":"84.5930","special_price_no_vat":"0.0000","final_price_no_vat":65.98,"base_price_no_vat":84.59,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"1483":{"id":1483,"sku":"ROY-200","parent":1483,"name":"Royal Canin Exigent Savour, 2 kg","price":"110.05","basePrice":"118.33","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-exigent-savour-400-g-copie-1483-3971.jpg","hasImage":1,"stepQuantity":"1.00","realStock":1000,"stock":1000,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-exigent-savour-2-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"2 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"118.3300","special_price":"0.0000","final_price":"110.05","base_price":"118.33","list_price":"0.0000","price_no_vat":"106.6000","special_price_no_vat":"0.0000","final_price_no_vat":99.14,"base_price_no_vat":106.6,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"23.0223","special_price":"0.0000","final_price":"21.41","base_price":"23.02","list_price":"0.0000","price_no_vat":"20.7401","special_price_no_vat":"0.0000","final_price_no_vat":19.29,"base_price_no_vat":20.74,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"3788":{"id":3788,"sku":"CHERI-6","parent":3788,"name":"Cherie Adult Urinary Cat Pui in Sos de Dovleac 80 g","price":"8.04","basePrice":"8.04","currency":"Lei","brand":"Cherie","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/cherie-adult-urinary-cat-ton-cu-morcovi-in-sos-copie-176413.png","hasImage":1,"stepQuantity":"1.00","realStock":973,"stock":973,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/cherie-adult-urinary-cat-pui-in-sos-de-dovleac.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"1x80 g","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"8.0400","special_price":"0.0000","final_price":"8.04","base_price":"8.04","list_price":"0.0000","price_no_vat":"7.2400","special_price_no_vat":"0.0000","final_price_no_vat":7.24,"base_price_no_vat":7.24,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"1.5643","special_price":"0.0000","final_price":"1.56","base_price":"1.56","list_price":"0.0000","price_no_vat":"1.4086","special_price_no_vat":"0.0000","final_price_no_vat":1.41,"base_price_no_vat":1.41,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"5418":{"id":5418,"sku":"ZAZA-3","parent":5418,"name":"Hrana Uscata Completa pentru Pisici adulte, Zaza, Peste, 1 kg","price":"7.35","basePrice":"7.90","currency":"Lei","brand":"Zaza","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/hrana-uscata-completa-pentru-pisici-adulte-zaza-vita-1-kg-copie-106083.jpg","hasImage":1,"stepQuantity":"1.00","realStock":985,"stock":985,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/hrana-uscata-completa-pentru-pisici-adulte-zaza-peste-1-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"1 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"7.9000","special_price":"0.0000","final_price":"7.35","base_price":"7.90","list_price":"0.0000","price_no_vat":"7.1200","special_price_no_vat":"0.0000","final_price_no_vat":6.62,"base_price_no_vat":7.12,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"1.5370","special_price":"0.0000","final_price":"1.43","base_price":"1.54","list_price":"0.0000","price_no_vat":"1.3853","special_price_no_vat":"0.0000","final_price_no_vat":1.29,"base_price_no_vat":1.39,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"315":{"id":315,"sku":"ROY-2","parent":315,"name":"Royal Canin Sensible 33, 2 KG","price":"107.87","basePrice":"115.99","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/Royal-Canin-Sensible.jpg-314-7657.jpg","hasImage":1,"stepQuantity":"1.00","realStock":9985,"stock":9985,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-sensible-33-2-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"2 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"115.9900","special_price":"0.0000","final_price":"107.87","base_price":"115.99","list_price":"0.0000","price_no_vat":"104.5000","special_price_no_vat":"0.0000","final_price_no_vat":97.18,"base_price_no_vat":104.5,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"22.5671","special_price":"0.0000","final_price":"20.99","base_price":"22.57","list_price":"0.0000","price_no_vat":"20.3316","special_price_no_vat":"0.0000","final_price_no_vat":18.91,"base_price_no_vat":20.33,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"323":{"id":323,"sku":"ROY-4","parent":323,"name":"Royal Canin Sensible 33, 10 KG","price":"364.90","basePrice":"392.37","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/Royal-Canin-Sensible.jpg-314-7657.jpg","hasImage":1,"stepQuantity":"1.00","realStock":20,"stock":20,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-sensible-33-10-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"10 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"392.3700","special_price":"0.0000","final_price":"364.90","base_price":"392.37","list_price":"0.0000","price_no_vat":"353.4900","special_price_no_vat":"0.0000","final_price_no_vat":328.74,"base_price_no_vat":353.49,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"76.3397","special_price":"0.0000","final_price":"71.00","base_price":"76.34","list_price":"0.0000","price_no_vat":"68.7752","special_price_no_vat":"0.0000","final_price_no_vat":63.96,"base_price_no_vat":68.77,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"2977":{"id":2977,"sku":"ROY-355","parent":2977,"name":"Royal Canin Dental Care Adult hrana uscata pisica, reducerea formarii tartrului, 400 g","price":"30.28","basePrice":"32.56","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g-492999.jpg","hasImage":1,"stepQuantity":"1.00","realStock":867,"stock":867,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-dental-care-adult-hrana-uscata-pisica-reducerea-formarii-tartrului-400-g.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"400 g","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"32.5600","special_price":"0.0000","final_price":"30.28","base_price":"32.56","list_price":"0.0000","price_no_vat":"29.3300","special_price_no_vat":"0.0000","final_price_no_vat":27.28,"base_price_no_vat":29.33,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"6.3349","special_price":"0.0000","final_price":"5.89","base_price":"6.33","list_price":"0.0000","price_no_vat":"5.7065","special_price_no_vat":"0.0000","final_price_no_vat":5.31,"base_price_no_vat":5.7,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"2988":{"id":2988,"sku":"ROY-366","parent":2988,"name":"Royal Canin Sterilised 7+ hrana uscata pisica sterilizata, 1.5 kg","price":"88.94","basePrice":"95.63","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg-735686.jpg","hasImage":1,"stepQuantity":"1.00","realStock":913,"stock":913,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-sterilised-7-hrana-uscata-pisica-sterilizata-1-5-kg.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"1.5 kg","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"95.6300","special_price":"0.0000","final_price":"88.94","base_price":"95.63","list_price":"0.0000","price_no_vat":"86.1500","special_price_no_vat":"0.0000","final_price_no_vat":80.13,"base_price_no_vat":86.15,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"18.6058","special_price":"0.0000","final_price":"17.30","base_price":"18.61","list_price":"0.0000","price_no_vat":"16.7614","special_price_no_vat":"0.0000","final_price_no_vat":15.59,"base_price_no_vat":16.77,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""},"3002":{"id":3002,"sku":"ROY-379","parent":3002,"name":"Royal Canin Appetite Control Care, hrana umeda pisici, adult sterilizat, reglarea apetitului, (in sos), 1 x85g","price":"7.15","basePrice":"7.69","currency":"Lei","brand":"Royal Canin","category":"Hrana Uscata Pisici","image":"https:\/\/gomagcdn.ro\/domains\/petmax.ro\/files\/product\/medium\/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g-783667.jpg","hasImage":1,"stepQuantity":"1.00","realStock":806,"stock":806,"stockStatus":"instock","orderMinimQuantity":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici\/royal-canin-appetite-control-care-hrana-umeda-pisici-adult-sterilizat-reglarea-apetitului-in-sos-1-x85g.html","vat":11,"packages":[],"versions":null,"version":[{"name":"Cantitate","value":"1 x 85 g","icon":""}],"currencies":{"Lei":{"currency":"Lei","key":"RON","multiplier":"1","price":"7.6900","special_price":"0.0000","final_price":"7.15","base_price":"7.69","list_price":"0.0000","price_no_vat":"6.9300","special_price_no_vat":"0.0000","final_price_no_vat":6.44,"base_price_no_vat":6.93,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"},"Euro":{"currency":"Euro","key":"EUR","multiplier":"5.13979","price":"1.4962","special_price":"0.0000","final_price":"1.39","base_price":"1.50","list_price":"0.0000","price_no_vat":"1.3483","special_price_no_vat":"0.0000","final_price_no_vat":1.25,"base_price_no_vat":1.35,"list_price_no_vat":"0.0000","price_with_ecotax":"0.0000"}},"priceListQuantity":[],"hasConfigurationOptions":0,"productConfigurationsStockData":[],"basePriceWithVatCurrency":"","finalPriceWithVatCurrency":""}}},"ajaxLoadProductDetails":"https:\/\/www.petmax.ro\/product\/ajax\/details","productsStockDecimals":"2","theme":{"GFX":"https:\/\/www.petmax.ro\/themes\/fashion\/gfx\/"},"orderSummaryUrl":"https:\/\/www.petmax.ro\/checkout-summary","secureForms":{"isSecure":false,"name":"607a5d3e4a4a1b21ee8feca543979ef4","value":"fa99e1dbd6c42fa3d9f080370b505ced"},"settings":{"doNotSelectVersion":false,"displayCategoryIconInMenu":false,"asyncClick":true,"ajaxCheckoutCheck":false,"saveOrderUsingAjax":false,"orderCheckoutEmailNotRequired":false,"orderCheckoutPhoneNotRequired":false,"phoneLengthsByCountry":{"176":"10,11"},"displayPRPAsBasePrice":"0","discountDisplayType":"percent","addToCartPopupDisplayTime":"5","countdownTimeUnit":{"timeUnitDays":"d","timeUnitHours":"h","timeUnitMinutes":"m","timeUnitSeconds":"s"},"countdownTimeUnitIncludeDays":false,"countdownTimeUnitExcludeSeconds":false,"reloadPageOnVersionClick":false},"addToCartPopup":"{\"blocking\":false,\"template\":\"\\n<div id=\\\"-g-addtocart-popup-default\\\">\\n<div style=\\\"display:none;\\\" class=\\\"add2cart catListPP\\\"><\\\/div>\\n<div class=\\\"clear catListPP\\\"><\\\/div>\\n<div class=\\\"add2cart-pp catListPP\\\">\\n\\t<div class=\\\"-g-addtocart-popup-holder\\\" style=\\\"display: flex;justify-content: space-between;flex-direction: row;align-items: center;\\\">\\n\\t\\t<i class=\\\"fa fa-shopping-bag -g-shopping-bag\\\" aria-hidden=\\\"true\\\"><\\\/i>\\n\\t\\t<div style=\\\"overflow: hidden;padding:0 15px;width:100%;text-align: left;\\\">\\n\\t\\t\\t\\t\\t\\t\\t<p class=\\\"prod-det-ttl\\\" id=\\\"addedProduct\\\"><\\\/p>\\n\\t\\t\\t\\t<p class=\\\"pop-r-txt\\\">A fost adaugat in cosul de cumparaturi!<\\\/p>\\n\\t\\t\\t\\t\\t<\\\/div>\\n\\t\\t<i class=\\\"fa fa-times close-pp\\\" aria-hidden=\\\"true\\\"><\\\/i>\\n\\t<\\\/div>\\n\\n\\t<div class=\\\"pop-r-txt pop-r-txt-cart-changed\\\" style=\\\"color: #e96f56;\\\"><\\\/div>\\n\\n\\t<div style=\\\"display: flex;justify-content: space-between;align-items: center;margin: 12px 0 3px;gap: 6px;\\\">\\n\\t\\t<a href=\\\"https:\\\/\\\/www.petmax.ro\\\/cos-de-cumparaturi\\\" class=\\\"btn  fl\\\">Vezi cosul<\\\/a>\\n\\t\\t<a href=\\\"https:\\\/\\\/www.petmax.ro\\\/finalizeaza-comanda\\\" class=\\\"btn btn-cmd fr\\\">Finalizeaza Comanda<\\\/a>\\n\\t<\\\/div>\\n<\\\/div> <!-- end add to cart popup -->\\n\\n<script>\\n\\t$(document).ready(function(){\\n\\t\\t$('.close-pp').click(function(){\\n\\t\\t\\t$('.add2cart-pp').removeClass('visible');\\n\\t\\t});\\n\\t});\\n<\\\/script>\\n\\n<\\\/div>\\n\",\"emptyCustom\":\"\\n<style><\\\/style>\\n<style><\\\/style>\\n<div class=\\\"widget-popup widget -g-addtocart-popup-custom\\\">\\n\\t<style>\\n\\t\\t.fancybox-skin {overflow: hidden;}\\n\\t\\t.fancybox-content {padding: 0;}\\n\\n\\t\\t.widget-content{max-width: 570px;margin: auto;padding:20px;}\\n\\t\\t.widget-content .gomagPopup-text-before, .widget-content .gomagPopup-text-after{font-weight: 300;font-size: 15px;line-height: 1.4;text-align: left;padding:20px 15px 15px;}\\n\\t\\t.widget-content .gomagPopup-text-after{font-weight: 600;font-size: 18px;color: #0860a7;max-width: 570px;margin: 0;}\\n\\t\\t.widget-content h1{font-weight: 300;font-size: 28px;margin-bottom:20px;}\\n\\t\\t.widget-content p{margin-bottom:10px;}\\n\\t\\t.widget-content .add-cart-slider-popup .default-slider .container-h{padding:0;}\\n\\t\\t.widget-custom-button-holder {display: flex;flex-wrap: wrap;align-items: center;justify-content: center;gap: 6px;padding-top: 10px;cursor: auto; text-align: center;}\\n\\n\\t\\t@media screen and (max-width: 400px){\\n\\t\\t\\t.widget-custom-button-holder .btn{width:100%;margin-bottom:0;}\\n\\t\\t}\\n\\t<\\\/style>\\n\\t<div class=\\\"widget-content\\\" style=\\\"\\n\\t\\t\\t\\t\\n\\t\\t\\t\\t\\n\\t\\t\\t\\t\\\"\\n\\t\\t\\t>\\n\\t\\t<div class=\\\"gomagPopup-text-before Gomag-PopUp pop-r-txt\\\" style=\\\"cursor: auto; text-align: center;\\\">\\n\\t\\t\\t<h1 style=\\\"font-size:22px;text-align:center;\\\"><strong>{{productName}}<\\\/strong><\\\/h1>\\n\\n\\t\\t\\t<p style=\\\"font-size:16px;text-align:center;\\\">Produsul a fost adaugat cu succes in cosul tau de cumparaturi!<\\\/p>\\n\\n\\t\\t\\t\\n\\t\\t<\\\/div>\\n\\t\\t\\n\\t\\t<div class=\\\"widget-custom-button-holder\\\">\\n\\t\\t\\t<a href=\\\"https:\\\/\\\/www.petmax.ro\\\/cos-de-cumparaturi\\\" class=\\\"btn \\\">Vezi cosul<\\\/a>\\n\\t\\t\\t<a href=\\\"https:\\\/\\\/www.petmax.ro\\\/finalizeaza-comanda\\\" class=\\\"btn btn-cmd\\\">Finalizeaza Comanda<\\\/a>\\n\\t\\t\\t<div class=\\\"clear\\\"><\\\/div>\\n\\t\\t<\\\/div>\\n\\t\\t\\n\\t\\t<div class=\\\"add-cart-slider-popup -g-addtocart-custom-products\\\">\\n\\t\\t\\t{{recommendedProducts}}\\n\\t\\t<\\\/div>\\n\\t\\t<div class=\\\"clear\\\"><\\\/div>\\n\\t<\\\/div>\\n\\n\\t<script>\\n\\t\\t$(document).ready(function(){\\n\\t\\t\\tvar productBox_item = $('.widget-content .product-box').length\\n\\t\\t\\t\\tproductBox_item <= 2 ? $('.widget-content').css('max-width', '570px') : $('.widget-content').css('max-width', '840px');\\n\\t\\t\\tvar elementExists = $('.slide-item-component').data('owlCarousel');\\n\\t\\t\\tif(elementExists !== undefined)\\n\\t\\t\\t{\\n\\t\\t\\t\\t$('.slide-item-component').data('owlCarousel').destroy();\\n\\t\\t\\t}\\n\\t\\t\\t\\n\\t\\t\\t$('.slide-item-component').owlCarousel({\\n\\t\\t\\t\\titems: (productBox_item <= 2 ? 2 : 3),\\n\\t\\t\\t\\tnavigation:true,\\n\\t\\t\\t\\tpagination:false,\\n\\t\\t\\t\\titemsCustom : [\\n\\t\\t\\t\\t\\t[0,2],[479,2],[768, 2],\\n\\t\\t\\t\\t\\t[979, (productBox_item <= 2 ? 2 : 3)],\\n\\t\\t\\t\\t\\t[1199, (productBox_item <= 2 ? 2 : 3)]\\n\\t\\t\\t\\t]\\n\\t\\t\\t});\\n\\t\\t\\t\\n\\t\\t\\t$.Gomag.bind('Product\\\/Add\\\/To\\\/Cart\\\/After', function addToCartSecondaryPopup(response, data){\\t\\n\\t\\t\\t\\t$('.-g-product-list-add-cart-'+data.product.id).text('Adaugat in cos').removeClass('btn-cmd');\\n\\t\\t\\t});\\n\\t\\t});\\n\\t<\\\/script>\\n<\\\/div>\",\"simpleTemplateLimitReached\":\"\\n<div id=\\\"-g-addtocart-popup-default-limit-reached\\\">\\n<div style=\\\"display:none;\\\" class=\\\"add2cart catListPP\\\"><\\\/div>\\n<div class=\\\"clear catListPP\\\"><\\\/div>\\n<div class=\\\"add2cart-pp catListPP\\\">\\n\\t<div style=\\\"display: flex;justify-content: space-between;flex-direction: row;align-items: center;\\\">\\n\\t\\t<i class=\\\"fa fa-shopping-bag\\\" aria-hidden=\\\"true\\\"><\\\/i>\\n\\t\\t<div style=\\\"overflow: hidden;padding:0 15px;width:100%;text-align: left;\\\">\\n\\t\\t\\t<p class=\\\"prod-det-ttl\\\">Cosul tau este plin!<\\\/p>\\n\\t\\t\\t<p class=\\\"pop-r-txt\\\">Finalizeaza comanda cu produsele din cos!<\\\/p>\\n\\t\\t<\\\/div>\\n\\t\\t<i class=\\\"fa fa-times close-pp\\\" aria-hidden=\\\"true\\\"><\\\/i>\\n\\t<\\\/div>\\n\\n\\t<div style=\\\"display: flex;justify-content: space-between;flex-direction: row;align-items: center;margin: 12px 0 3px;\\\">\\n\\t\\t<a href=\\\"https:\\\/\\\/www.petmax.ro\\\/cos-de-cumparaturi\\\" class=\\\"btn  fl\\\">Vezi cosul<\\\/a>\\n\\t\\t<a href=\\\"https:\\\/\\\/www.petmax.ro\\\/finalizeaza-comanda\\\" class=\\\"btn btn-cmd fr\\\">Finalizeaza Comanda<\\\/a>\\n\\t<\\\/div>\\n<\\\/div> <!-- end add to cart popup -->\\n\\n<script>\\n\\t$(document).ready(function(){\\n\\t\\t$('.close-pp').click(function(){\\n\\t\\t\\t$('.add2cart-pp').removeClass('visible');\\n\\t\\t});\\n\\t});\\n<\\\/script>\\n\\n<\\\/div>\\n\",\"simpleTemplateProductOutOfStock\":\"\\n<div id=\\\"-g-addtocart-popup-default-product-out-of-stock\\\">\\n<div style=\\\"display:none;\\\" class=\\\"add2cart catListPP\\\"><\\\/div>\\n<div class=\\\"clear catListPP\\\"><\\\/div>\\n<div class=\\\"add2cart-pp catListPP\\\" style=\\\"background-color: #e96f56;padding: 20px;\\\">\\n\\t<div style=\\\"display: flex;justify-content: space-between;flex-direction: row;align-items: center;\\\">\\n\\t\\t<i class=\\\"fa fa-shopping-bag\\\" aria-hidden=\\\"true\\\" style=\\\"color: #fff;\\\"><\\\/i>\\n\\t\\t<div  style=\\\"color: #fff;padding: 10px;\\\">\\n\\t\\t\\t<p class=\\\"prod-det-ttl\\\" style=\\\"color: #fff;\\\">Ne pare rau, stoc insuficient!<\\\/p>\\n\\t\\t\\t\\n\\t\\t\\t<p class=\\\"pop-r-txt\\\" style=\\\"color: #fff;\\\">Produsul nu a fost adaugat in cosul de cumparaturi!<\\\/p>\\n\\t\\t<\\\/div>\\n\\t\\t<i class=\\\"fa fa-times close-pp\\\" aria-hidden=\\\"true\\\" style=\\\"color: #fff;\\\"><\\\/i>\\n\\t<\\\/div>\\n<\\\/div> <!-- end add to cart popup -->\\n<script>\\n\\t$(document).ready(function(){\\n\\t\\t$('.close-pp').click(function(){\\n\\t\\t\\t$('.add2cart-pp').removeClass('visible');\\n\\t\\t});\\n\\t});\\n<\\\/script>\\n<\\\/div>\"}","ajaxComponentsReload":"https:\/\/www.petmax.ro\/components.js","languages":{"ro":{"id":"4","name":"Romana","key":"ro","data":"Ro_ro","selected":true,"url":null,"redirectUrl":"https:\/\/www.petmax.ro"}},"currencies":{"1":{"name":"Lei","currency":"RON","id":1,"url":"https:\/\/www.petmax.ro\/hrana-uscata-pisici?sc=1","selected":1}},"mainDomain":"https:\/\/www.petmax.ro","checkPhoneNumberUrl":"https:\/\/www.petmax.ro\/ajax-check-phone-number","cookiePolicyCookieName":"g_c_consent"});
				setTimeout(function(){$.Gomag.displayPricesBox()}, 2000);
			})
			let libraryValues = {
				orderSummaryUrl : "https://www.petmax.ro/checkout-summary"
			}
		</script>
		<script src="https://gomagcdn.ro/themes/fashion/js/library.js?v=92751324-4.213" data-values="{&quot;orderSummaryUrl&quot;: &quot;https://www.petmax.ro/checkout-summary&quot;}"></script>
		
		<script>
			/*$(document).ready(function(){
				document.getElementsByTagName('body')[0].classList.remove('loading');
			});*/
		</script>
		<!-- ra: 213.157.186.67-->
	


<iframe height="0" width="0" style="display: none; visibility: hidden;"></iframe><script type="text/javascript" id="__gomagWidget" async="" src="https://www.petmax.ro/widget.js?c=6"></script><div id="vfap9euifhak1759678585715" class="widget-visible"><iframe src="about:blank" frameborder="0" scrolling="no" width="64px" height="60px" style="outline:none !important; visibility:visible !important; resize:none !important; box-shadow:none !important; overflow:visible !important; background:none !important; opacity:1 !important; filter:alpha(opacity=100) !important; -ms-filter:progid:DXImageTransform.Microsoft.Alpha(Opacity 1}) !important; -mz-opacity:1 !important; -khtml-opacity:1 !important; top:auto !important; right:20px !important; bottom:20px !important; left:auto !important; position:fixed !important; border:0 !important; min-height:60px !important; min-width:64px !important; max-height:60px !important; max-width:64px !important; padding:0 !important; margin:0 !important; -moz-transition-property:none !important; -webkit-transition-property:none !important; -o-transition-property:none !important; transition-property:none !important; transform:none !important; -webkit-transform:none !important; -ms-transform:none !important; width:64px !important; height:60px !important; display:block !important; z-index:1000003 !important; background-color:transparent !important; cursor:none !important; float:none !important; border-radius:unset !important; pointer-events:auto !important; clip:auto !important; color-scheme:light !important;" id="k2kig1ogtd6k1759678585766" class="" title="chat widget"></iframe><iframe src="about:blank" frameborder="0" scrolling="no" width="350px" height="520px" style="outline:none !important; visibility:visible !important; resize:none !important; box-shadow:none !important; overflow:visible !important; background:none !important; opacity:1 !important; filter:alpha(opacity=100) !important; -ms-filter:progid:DXImageTransform.Microsoft.Alpha(Opacity 1}) !important; -mz-opacity:1 !important; -khtml-opacity:1 !important; top:auto !important; right:20px !important; bottom:98px !important; left:auto !important; position:fixed !important; border:0 !important; min-height:520px !important; min-width:350px !important; max-height:520px !important; max-width:350px !important; padding:0 !important; margin:0 !important; -moz-transition-property:none !important; -webkit-transition-property:none !important; -o-transition-property:none !important; transition-property:none !important; transform:none !important; -webkit-transform:none !important; -ms-transform:none !important; width:350px !important; height:520px !important; display:none !important; z-index:1000002 !important; background-color:transparent !important; cursor:none !important; float:none !important; border-radius:18px !important; pointer-events:auto !important; clip:auto !important; color-scheme:light !important;" id="c7b7tjsa8n5c1759678586435" class="" title="chat widget"></iframe><iframe src="about:blank" frameborder="0" scrolling="no" height="30px" style="outline:none !important; visibility:visible !important; resize:none !important; box-shadow:none !important; overflow:visible !important; background:none !important; opacity:1 !important; filter:alpha(opacity=100) !important; -ms-filter:progid:DXImageTransform.Microsoft.Alpha(Opacity 1}) !important; -mz-opacity:1 !important; -khtml-opacity:1 !important; top:auto !important; right:20px !important; bottom:30px !important; left:auto !important; position:fixed !important; border:0 !important; min-height:45px !important; min-width:350px !important; max-height:45px !important; max-width:350px !important; padding:0 !important; margin:0 !important; -moz-transition-property:none !important; -webkit-transition-property:none !important; -o-transition-property:none !important; transition-property:none !important; transform:none !important; -webkit-transform:none !important; -ms-transform:none !important; width:350px !important; height:45px !important; display:none !important; z-index:1000002 !important; background-color:transparent !important; cursor:none !important; float:none !important; border-radius:unset !important; pointer-events:auto !important; clip:auto !important; color-scheme:light !important;" id="g60h8dg74q081759678586445" class="" title="chat widget"></iframe><iframe src="about:blank" frameborder="0" scrolling="no" width="360px" height="145px" style="outline:none !important; visibility:visible !important; resize:none !important; box-shadow:none !important; overflow:visible !important; background:none !important; opacity:1 !important; filter:alpha(opacity=100) !important; -ms-filter:progid:DXImageTransform.Microsoft.Alpha(Opacity 1}) !important; -mz-opacity:1 !important; -khtml-opacity:1 !important; top:auto !important; right:20px !important; bottom:90px; left:auto !important; position:fixed !important; border:0 !important; min-height:145px !important; min-width:360px !important; max-height:145px !important; max-width:360px !important; padding:0 !important; margin:0 !important; -moz-transition-property:none !important; -webkit-transition-property:none !important; -o-transition-property:none !important; transition-property:none !important; transform:none !important; -webkit-transform:none !important; -ms-transform:none !important; width:360px !important; height:145px !important; display:none !important; z-index:auto !important; background-color:transparent !important; cursor:none !important; float:none !important; border-radius:unset !important; pointer-events:auto !important; clip:auto !important; color-scheme:light !important;" id="s41g41ikfc5k1759678586431" class="" title="chat widget"></iframe><iframe src="about:blank" frameborder="0" scrolling="no" width="124px" height="95px" style="outline:none !important; visibility:visible !important; resize:none !important; box-shadow:none !important; overflow:visible !important; background:none !important; opacity:1 !important; filter:alpha(opacity=100) !important; -ms-filter:progid:DXImageTransform.Microsoft.Alpha(Opacity 1}) !important; -mz-opacity:1 !important; -khtml-opacity:1 !important; top:auto !important; right:0px !important; bottom:30px !important; left:auto !important; position:fixed !important; border:0 !important; min-height:95px !important; min-width:124px !important; max-height:95px !important; max-width:124px !important; padding:0 !important; margin:0px 0 0 0 !important; -moz-transition-property:none !important; -webkit-transition-property:none !important; -o-transition-property:none !important; transition-property:none !important; transform:rotate(0deg) translateZ(0); -webkit-transform:rotate(0deg) translateZ(0); -ms-transform:rotate(0deg) translateZ(0); width:124px !important; height:95px !important; display:block !important; z-index:1000004 !important; background-color:transparent !important; cursor:none !important; float:none !important; border-radius:unset !important; pointer-events:auto !important; clip:auto !important; color-scheme:light !important; -moz-transform:rotate(0deg) translateZ(0); -o-transform:rotate(0deg) translateZ(0); transform-origin:0; -moz-transform-origin:0; -webkit-transform-origin:0; -o-transform-origin:0; -ms-transform-origin:0;" id="xqkubs2sk2t41759678585780" class="" title="chat widget"></iframe></div><div class="ckPolicyGomag" style="background:#2d2d2dd4;color:#fff;"> 	<style> 	.fancybox-ck-container{z-index:9999999999;} 	.ckPolicyGomag{position: fixed;bottom: 10px;left: 10px;padding: 15px;width: 100%;max-width: 250px;font-weight: 400;font-size: 12px;line-height: 1.6;border-radius: 4px;opacity: 1;backdrop-filter: blur(6px);box-shadow: 1px 2px 8px 0 rgb(0 0 0 / 35%);z-index: 999999999999;} 	.ckContentBlocked{position: fixed;width: 100%;height: 100%;top: 0;left: 0;background: #00000060;backdrop-filter: blur(2px);z-index: 999999999;} 	.cc-content{line-height:1.6;} 	.cc-content.cc-limit{overflow: auto;max-height: 55px;} 	.cc-content.cc-limit.cc-full-text{overflow: hidden;max-height: 100%;} 	.cc-content.cc-limit::-webkit-scrollbar {width: 4px;} 	.cc-content.cc-limit::-webkit-scrollbar-track {background:rgba(0,0,0,0.2);-webkit-border-radius: 10px;border-radius: 10px;} 	.cc-content.cc-limit::-webkit-scrollbar-thumb {-webkit-border-radius: 10px;border-radius: 10px;background: #888;} 	.cc-content.cc-limit::-webkit-scrollbar-thumb:window-inactive {background: background: #888ed;} 	.ck-accept{text-align: center;margin-top: 10px;} 	.cc-content a{font-weight:700;text-decoration:underline;color:#fff;} 	@media screen and (max-width: 480px){ 		.ckPolicyGomag{font-size:11px;bottom: 0;left:0;max-width: 100%;border-radius: 4px 4px 0 0;} 	} 	</style> 	 	<div class="cc-holder"> 		<p class="cc-content cc-limit">Acest website sau tool-urile externe, folosesc cookie-uri necesare pentru buna lui functionare, in scopurile descrise in politica de cookie-uri. Pentru a afla mai multe despre acestea si despre modul in care poti sa revoci acordul pentru cookie-urile folosite, te rugam sa consulti <a href="https://www.petmax.ro/politica-de-cookies" onclick="event.preventDefault();$.Gomag.openDefaultPopup(&quot;.cookiePolicyPopup&quot;, {&quot;iframe&quot;:{&quot;css&quot;:{&quot;width&quot;:&quot;800px&quot;}},&quot;src&quot;:&quot;https://www.petmax.ro/politica-de-cookies?type=popup&quot;,&quot;baseClass&quot;:&quot;fancybox-ck-container&quot;});$.Gomag.setCookie(&quot;widget1&quot;, &quot;1&quot;, 31536000000, false);">Politica de Cookies</a>. Prin inchiderea acestui mesaj de notificare, derularea paginii, accesarea link-urilor sau continuarea navigarii in website in orice fel, iti dai acceptul pentru folosirea de cookie-uri.</p><a href="#" class="cc-switch-text -g-no-url" data-text-swap="Citeste mai putin" style="display:block;font-size:12px;text-align:right;margin-top:2px;text-decoration:underline;color:#fff;">Citeste mai mult</a> 		<div class="ck-accept"> 			<a id="__gomagCookiePolicy" href="#" class="btn sm btn-cmd -g-cookie-policy -g-no-url" style="margin-bottom:0;vertical-align:bottom;padding: 0 9px!important;"> 				Sunt de acord 			</a> 							<a id="__gomagCookiePolicyRefuse" href="#" class="-g-no-url" style="display:inline-block;font-size: 11px!important;padding: 0 9px!important;line-height: 25px!important;margin-top: 5px;border-radius: 4px;vertical-align:bottom;color:#fff;border: 1px solid #fff;"> 					Refuz 				</a> 					</div> 	</div> 	 	<script> 	$(document).ready(function () {  		var cc_length = $('.cc-content').text().length; 		if(cc_length > 200){ 			$('.cc-content').addClass('cc-limit'); 			$('.cc-content').after('<a href="#" class="cc-switch-text -g-no-url" data-text-swap="Citeste mai putin" style="display:block;font-size:12px;text-align:right;margin-top:2px;text-decoration:underline;color:#fff;">Citeste mai mult</a>'); 		}  		$(document).on('click', '.cc-switch-text', function(){ 			$(this).prev().toggleClass('cc-full-text'); 			if ($(this).text() == $(this).data('text-swap')) { 				$(this).text($(this).data('text-original')); 			} else { 				$(this).data('text-original', $(this).text()); 				$(this).text($(this).data('text-swap')); 			} 		});  		$('#__gomagCookiePolicy').on('click', function(){ 			$.Gomag.setCookie('widget1', '1', 31536000000, false); 			$.Gomag.setCookie('g_c_consent', '1', 31536000000, false); 			$.Gomag.trigger('Cookie/Policy/Consent/Granted'); 			$('.ckPolicyGomag, .ckContentBlocked').slideUp('fast').remove(); 		});  		$('#__gomagCookiePolicyRefuse').on('click', function(){ 			$.Gomag.setCookie('widget1', '-1', 86400000, false); 			$.Gomag.setCookie('g_c_consent', '-1', 86400000, false); 			$.Gomag.trigger('Cookie/Policy/Consent/Denied'); 			$('.ckPolicyGomag, .ckContentBlocked').slideUp('fast').remove(); 		}); 	}); 	</script> </div></body></html>
"""


page_data = [
  {
    'url':'https://www.petmax.ro/hrana-uscata-pisici?p={page}',
    'csv':'petmax-hrana-uscata-pisici.csv',
    'start':0,
    'end':16,
    'step':1
  },
  {
    'url':'https://www.petmax.ro/hrana-umeda-pisici?p={page}',
    'csv':'petmax-hrana-umeda-pisici.csv',
    'start':0,
    'end':13,
    'step':1
  },
  {
    'url':'https://www.petmax.ro/diete-veterinare-pisici?p={page}',
    'csv':'petmax-diete-veterinare-pisici.csv',
    'start':0,
    'end':9,
    'step':1
  },
  {
    'url':'https://www.petmax.ro/lapte-praf-pisici?p={page}',
    'csv':'petmax-lapte-praf-pisici.csv',
    'start':0,
    'end':1,
    'step':1
  },
  {
    'url':'https://www.petmax.ro/hrana-uscata-caini?p={page}',
    'csv':'petmax-hrana-uscata-caini.csv',
    'start':0,
    'end':28,
    'step':1
  },  
  {
    'url':'https://www.petmax.ro/hrana-umeda-caini?p={page}',
    'csv':'petmax-hrana-umeda-caini.csv',
    'start':0,
    'end':11,
    'step':1
  },
  {
    'url':'https://www.petmax.ro/diete-veterinare-caini?p={page}',
    'csv':'petmax-diete-veterinare-caini.csv',
    'start':0,
    'end':13,
    'step':1
  },
  {
    'url':'https://www.petmax.ro/recompense-delicioase-caini?p={page}',
    'csv':'petmax-recompense-delicioase-caini.csv',
    'start':0,
    'end':13,
    'step':1
  }
]


def extract(url):
  print(url)
  headers = {'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'}
  r = requests.get(url,headers)
  print(r.status_code)
  soup = BeautifulSoup(r.content,'html.parser')
  #soup = BeautifulSoup(SAMPLE_HTML,'html.parser')
  #print(soup)
  return soup

def transform(soup):
  divs = soup.find_all('div', class_='product-box')
  print(len(divs))
  for item in divs:
    name = item.find('h2', class_='title-holder').find('a').text.strip()
    try:
      price = item.find('div', class_='price').find('s').text.strip().replace(' Lei','').replace(' RON','').replace(',','.')
      assert price != ''
      price_sale = item.find('div', class_='price').find('span').text.strip().replace(' Lei','').replace(' RON','').replace(',','.')
    except:
      price = item.find('div', class_='price').find('span').text.strip().replace(' Lei','').replace(' RON','').replace(',','.')
      price_sale = ''

    product = {
      'name': name,
      'price': price,
      'price_sale': price_sale
    }
    productlist.append(product)
  return

def load(productlist, csv):
  df = pd.DataFrame(productlist)
  print(df.head())
  df.to_csv(csv,index=False)
  return

for page in page_data:
  productlist = []
  for i in range(page['start'],page['end'],page['step']):
  #for i in range(0,1,1):
    time.sleep(random.randint(20,40))
    try:
      soup = extract(page['url'].format(page=i))
      transform(soup)
    except: 
      traceback.print_exc()

  #print(productlist)
  load(productlist,page['csv'])