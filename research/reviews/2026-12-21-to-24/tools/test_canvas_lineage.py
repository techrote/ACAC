import copy,tempfile,unittest,struct
from pathlib import Path
from canvas_lineage import build,sha,PNG
class Lineage(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
  self.root=Path(self.temp.name)
  (self.root/'media').mkdir()
  self.img=PNG+struct.pack('>II',192,384)+bytes(9)
  (self.root/'media/abc.png').write_bytes(self.img)
  self.row=dict(id='abc',artwork='media/abc.png',model='gpt-6-astra',cohort='study',width=192,height=384,score=4)
  self.receipt=dict(public_id='abc',source_id='source-1',source_cohort='study',model='gpt-6-astra',width=192,height=384,hash=sha(self.img),path='private-not-sent',brief='private-not-sent')
  self.data=dict(schema_version=1,entries=[self.row,dict(id='other',model='terra',notes='keep exact')])
 def case(self,**fields):
  return build(self.data,[self.receipt|fields],self.root)
 def test_allowlist_and_same_gallery_id(self):
  out=self.case();self.assertEqual(out['entries'][1],self.data['entries'][1]);self.assertEqual(out['entries'][0]['id'],'abc')
  self.assertNotIn('private-not-sent',str(out));self.assertNotIn('source_job_id',out['entries'][0]['provenance'])
 def test_wrong_image_and_fields(self):
  for fields in (dict(hash='1'*64),dict(width=128),dict(source_id='../logs'),dict(source_cohort='foreign')):
   with self.assertRaises(ValueError):self.case(**fields)
 def test_duplicate_and_conflicting_provenance(self):
  with self.assertRaises(ValueError):build(self.data,[self.receipt,self.receipt],self.root)
  self.row['provenance']={'conflict':True}
  with self.assertRaises(ValueError):self.case()
 def test_only_explicit_proven_job_is_published(self):
  j=dict(source_artifact_id='source-1',source_batch_id='batch-a',source_job_id='job-07')
  with self.assertRaises(ValueError):build(self.data,[self.receipt],self.root,{'abc':j|dict(proven_job_receipt=False)})
  out=build(self.data,[self.receipt],self.root,{'abc':j|dict(proven_job_receipt=True)})
  self.assertEqual(out['entries'][0]['provenance']['source_job_id'],'job-07')
 def test_bad_media_path(self):
  self.row['artwork']='../abc.png'
  with self.assertRaises(ValueError):self.case()
if __name__=='__main__':unittest.main()
