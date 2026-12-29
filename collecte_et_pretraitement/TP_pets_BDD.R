library(tidyverse)
library(scales)
library(quanteda)
library(quanteda.textstats)
library(httr)
library(rvest)
library(polite)

### Fichier TP_pets_website.csv

##### Scraping sites web
url_start<-"https://fr.trustpilot.com/categories/animals_pets"

trustpilot_website<-function(url_start){

session <- bow(url_start)
session$user_agent<-"Googlebot"
message("Scraping ", url_start)
page<-nod(session, url_start) %>% 
  scrape(verbose=TRUE)
i<-page%>%html_elements(".styles_paginationWrapper__fukEb")%>%
  html_element("a.button_button__T34Lr:nth-child(5)")%>%
  html_text()%>%as.numeric()
website <- NULL

for (j in 1:i){
  url<-paste0(url_start,"?page=",j)
  Sys.sleep(5)
  session <- bow(url)
  session$user_agent<-"Googlebot"
  message("Scraping ", url)
  page<-nod(session, url) %>% 
      scrape(verbose=TRUE)
    
    company_card <- page %>%
      html_elements("div.styles_wrapper__2JOo2:nth-of-type(n+4)")
    
    website_name <- company_card %>%
      html_element("p.typography_heading-xs__jSwUz") %>%
      html_text()
    
    nb_avis <- company_card %>%
      html_element("p.typography_body-m__xgxZ_")%>%
      html_text()
    
    localisation <- company_card%>%
      html_element("span.styles_metadataItem__Qn_Q2")%>%
      html_text()

    type <- company_card %>%
      html_element("div.styles_desktop__U5iWw") %>%
      html_text()
    
    lien <- paste0("https://fr.trustpilot.com", company_card %>%
               html_element("a")%>%html_attr("href"))
      
    
    website <- rbind(website, data.frame(
      website_name = website_name, 
      TP_nb_avis = nb_avis,
      localisation = localisation,
      type = type,
      lien = lien
    ))
  print(paste("page",j, "has been scraped"))
    
j<-j+1

}
return(website)

}

website<-trustpilot_website(url_start = url_start)

##### Création du fichier TP_pets_website.csv
website<-website%>%mutate(TrustScore=str_split_i(TP_nb_avis,"\\|", 1)%>%
                      str_remove_all(., "[A-z]")%>%
                      str_replace(., ",", ".")%>%
                      as.numeric(),
                    TP_nb_avis=str_split_i(TP_nb_avis,"\\|",2)%>%
                      str_remove_all(., "[A-z]")%>%
                      str_remove_all(., "[:space:]")%>%
                      as.numeric()%>%
                      replace_na(.,0),
                    url_start=url_start,
                    nb_page=0,
                    cat=str_split(type, "·"))%>%
  unnest_wider(cat, names_sep = "_")

data_scrap<-website%>%filter(nb_avis>10)
write_csv(data_scrap, "TP_pets_website.csv")


### Fichier TP_pets_reviews.rds

##### Scraping reviews

trustpilot_reviews<-function(data){
  Sys.sleep(5)
  
  for (j in 1:nrow(data)) {
    i<-1
    b<-1
    
    
    while (b!="TRUE") {
      
      Sys.sleep(5)
      
      
      b<-http_error(paste0(data$lien[j], "?languages=all&page=", i))
      
      i<-i+1
      data$nb_page[j]<-i-2
      
    }
    print(paste0("nb_page of ", data$website_name[j], " has been fetched"))
    
  }
  
  i<-1
  reviews <- NULL
  # cat("\014")
  cat(paste0("The script will run on ", sum(data$nb_page), " pages!\n"))
  Sys.sleep(5)
  
  
  for (j in 1: nrow(data)){
    for (i in 1:data$nb_page[j]){
      url<-paste0(data$lien[j],"?languages=all&page=",i)
      Sys.sleep(5)
      session <- bow(url)
      session$user_agent<-"Googlebot"
      message("Scraping ", url)
      page<-nod(session, url) %>% 
        scrape(verbose=TRUE)
      
      review_card <- page %>%
        html_elements("div.styles_reviewCardInner__EwDq2")
      
      name <- review_card %>%
        html_element("span.typography_heading-xxs__QKBS8.typography_appearance-default__AAY17") %>%
        html_text()
      
      rating <- review_card %>%
        html_elements("div.star-rating_starRating__4rrcf.star-rating_medium__iN6Ty") %>%
        html_element("img")%>%
        html_attr("alt")%>%
        str_extract("[:digit:]")
      
      published <- review_card%>%
        html_elements(".styles_reviewContentwrapper__zH_9M")%>%
        html_element("p.typography_body-m__xgxZ_")%>%
        html_text()%>%
        str_remove("Date de l'expérience: ")
      
      verified <- review_card %>%
        html_element(".styles_detailsIcon__yqwWi") %>%
        html_text()
      
      title <- review_card %>%
        html_element("h2")%>%
        html_text()
      
      content <- review_card%>%
        html_elements(".styles_reviewContentwrapper__zH_9M")%>%
        html_element("p.typography_body-l__KUYFJ") %>%
        html_text2()
      
      
      reviews <- rbind(reviews, data.frame(
        website_name = data$website_name[j],
        name = name, 
        rating = rating,
        published = published,
        verified = verified,
        title = title, 
        content = content
      ))
      
      i<-i+1
    }
    print(paste0(data$website_name[j], " has been scraped"))
    
    j<-j+1
  }

  return(reviews)
}

hak<-trustpilot_reviews(data_scrap)


##### Création du fichier TP_pets_reviews.rds

hak<-read_rds("animaux_trustpilot_reviews.rds")

hak<-hak%>%rename(website_name=website, published=publishedDate, verified=verifiedOrder)

hak2<-hak%>%filter(website_name=="Pioui")

hak2<-hak2%>%mutate(text=case_when(
  is.na(content)~title,
  str_detect(title,"[a-z]…")==TRUE ~ content,
  str_equal(title, str_sub(content, start=1, end=str_count(title)))==TRUE ~ content, 
  .default= paste(title, content)
))

hak2%>%mutate(ID_Auth=paste0("ID_A_",cur_group_id()), .by=name)%>%select(ID_Auth)%>%unique()
hak2%>%group_by(name)%>%mutate(ID_Auth=paste0("ID_A_",cur_group_id()))%>%select(ID_Auth)%>%unique()
tp_r%>%slice(10)%>%select(text)%>%mutate(NRC=syuzhet::get_nrc_sentiment(text, language = "french"))%>%
  rename_with(~gsub(".", "_", .x, fixed = TRUE), .cols = everything())

t<-Sys.time()  
hak<-hak%>%group_by(name)%>%mutate(ID_Auth=paste0("ID_A_",cur_group_id()))%>%ungroup()%>%
  mutate(doc_id=paste0("text", row_number()),
  text=case_when(
    is.na(content)~title,
    str_detect(title,"[a-z]…")==TRUE ~ content,
    str_equal(title, str_sub(content, start=1, end=str_count(title)))==TRUE ~ content, 
    .default= paste(title, content)),
  nb_car=nchar(text),
  nb_token=ntoken(tokens(text)),
  nb_sentence=nsentence(text),
  ARI=textstat_readability(text, measure = "ARI")$ARI,
  CTTR=textstat_lexdiv(tokens(text), measure="CTTR")$CTTR)%>%
  select(-name)
Sys.time()-t  
# Time difference of 2.141114 mins

t<-Sys.time()
NRC<-syuzhet::get_nrc_sentiment(hak$text, language = "french")
Sys.time()-t
#Time difference of 50.93823 mins
NRC<-rename_with(
  NRC,
  ~ paste0("NRC_", .x, recycle0 = TRUE))

hak<-cbind(hak,NRC)

hak<-hak%>%relocate(any_of(c("website_name", "doc_id", "ID_Auth")))%>%relocate(any_of(c("rating", "published", "verified", starts_with("nb"))), .after=text)
hak$rating<-as.numeric(hak$rating)

######### Annotation POS
library(udpipe)
model <- udpipe_download_model(language = "french")

path <- model$file_model

t<-Sys.time()
annotation <- udpipe(hak, path, parallel.cores = 11)
h<-Sys.time()-t
# Time difference of 29.2031 mins
write_rds(annotation, "TP_pets_reviews_annotation.rds")

######### Finalisation
text_annot<-annotation%>%filter(upos%in%c("ADJ", "NOUN", "VERB"))%>%group_by(doc_id)%>% summarise(text_lemma=paste(lemma,collapse = " "))
hak<-hak%>%left_join(text_annot)

write_rds(hak, "TP_pets_reviews.rds")

write_csv(hak, "TP_pets_reviews.csv")
